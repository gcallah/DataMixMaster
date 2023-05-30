import data.db_connect as dbc
import hmda.aggr_query as agq
import hmda.flds_interface as flds_int
import hmda.flds_descrs as fldsd


def get_aggr_dict():
    fields = {}
    for fld_nm in agq.get_aggr_flds():
        for choice in flds_int.get_choices(fld_nm):
            fields.update({f'{flds_int.get_col_hdr(fld_nm, choice)}': 0})
    return fields


def aggr_exists(aggr_vals):
    # Making sure the aggregate does not already exist in the database
    if (len(dbc.select(db_nm=dbc.HMDA_DB,
        collect_nm=agq.AGGR_COLLECTION,
            filters=aggr_vals)) > 0):
        print("This aggregate is already present in your database.\n"
              "Stopping aggregation.")
        return True
    else:
        return False


def create_aggrs():
    """
    Create aggregates for the given states and years
    """

    client = dbc.connectDB()
    print(client)

    states = []
    with open('state_codes.txt') as file:
        for line in file:
            states.append(line.rstrip())

    years = [2018, 2019, 2020, 2021]
    states = ['CO', 'CT', 'DE', 'DC', 'FL', 'GA', 'HI', 'ID', 'IL', 'IN',
              'IA', 'KS', 'KY', 'LA']
    LIMIT = 99999999

    fields_dict = get_aggr_dict()

    for state in states:
        print('-=-=-=-=-=-=-=-=-')
        print(f'Creating aggregate for {state}')
        for year in years:
            print(f'Creating aggregate for {state} in the year {year}')
            aggr_vals = {fldsd.YEAR: year, fldsd.STATE: state}

            if aggr_exists(aggr_vals):
                return False

            aggr_vals.update(fields_dict)
            proj = agq.get_aggr_flds()
            docs = client[dbc.HMDA_DB][state].find(
                    {fldsd.YEAR: year}, projection=proj).limit(LIMIT)

            has_docs = False

            for doc in docs:
                for fld_nm in agq.get_aggr_flds():
                    choice = doc[fld_nm]
                    if (flds_int.is_range_fld(fld_nm)):
                        choice = flds_int.get_range_choice(fld_nm, choice)
                    else:
                        if not flds_int.is_valid_choice(fld_nm, choice):
                            choice = None
                    if choice is not None:
                        has_docs = True
                        aggr_nm = flds_int.get_col_hdr(fld_nm, choice)
                        aggr_vals[aggr_nm] += 1

            if has_docs:
                dbc.insert_doc(db_nm=dbc.HMDA_DB,
                               collect_nm=agq.AGGR_COLLECTION, doc=aggr_vals)
                print(f'Successfully inserted aggregate for {state} in {year}')
            else:
                print(f'There are no values availalbe for {state} in {year}')

    return True


def main():
    create_aggrs()


if __name__ == '__main__':
    main()
