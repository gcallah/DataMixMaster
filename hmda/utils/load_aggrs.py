import backendcore.data.db_connect as dbc
import geo_data.state_query as st

import hmda.aggr_query as agq
import hmda.flds_interface as flds_int
import hmda.flds_descrs as fldsd

LIMIT = 99999999


def get_aggr_dict(aggr_flds=None):
    fields = {}

    if aggr_flds is None:
        aggr_flds = agq.get_aggr_flds()

    for fld_nm in aggr_flds:
        for choice in flds_int.get_choices(fld_nm):
            fields.update({f'{flds_int.get_db_name(fld_nm, choice)}': 0})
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


def add_aggr_fld(aggr_fld):
    '''
    This updates current aggregates to include an additional field.
    Takes in a single field name.
    '''
    client = dbc.connectDB()
    print(client)

    states = st.fetch_state_codes()
    years = fldsd.YEARS
    years = [2022]

    for state in states:
        print('-=-=-=-=-=-=-=-=-')
        print(f'Creating aggregate for {state}')
        for year in years:
            print(f'Creating aggregate for {state} in the year {year}')

            aggr_vals = get_aggr_dict(aggr_flds=[aggr_fld])
            proj = {aggr_fld: 1, dbc.DB_ID: 0}
            filters = {fldsd.YEAR: year}
            has_docs = False

            docs = client[dbc.HMDA_DB][state].find(
                    filters, projection=proj).limit(LIMIT)
            for doc in docs:
                choice = doc[aggr_fld]
                if (flds_int.is_range_fld(aggr_fld)):
                    choice = flds_int.get_range_choice(aggr_fld, choice)
                else:
                    if not flds_int.is_valid_choice(aggr_fld, choice):
                        choice = None
                if choice is not None:
                    has_docs = True
                    aggr_nm = flds_int.get_db_name(aggr_fld, choice)
                    aggr_vals[aggr_nm] += 1

            if has_docs:
                filters[fldsd.STATE] = state
                dbc.update_doc(db_nm=dbc.HMDA_DB,
                               collect_nm=agq.AGGR_COLLECTION,
                               filters=filters,
                               update_dict=aggr_vals)
                print(f'Successfully inserted aggregate for {state} in {year}')
            else:
                print(f'There are no values availalbe for {state} in {year}')

    return True


def create_aggrs():
    """
    Create aggregates for the given states and years
    """

    client = dbc.connectDB()
    print(client)

    states = st.fetch_state_codes()
    states = ['AL']

    years = fldsd.YEARS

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
            
            curr_len = 0
            for doc in docs:
                curr_len += 1
                print(f'Working on document #{curr_len}', end='\r')
                for fld_nm in agq.get_aggr_flds():
                    choice = doc[fld_nm]
                    if (flds_int.is_range_fld(fld_nm)):
                        choice = flds_int.get_range_choice(fld_nm, choice)
                    else:
                        if not flds_int.is_valid_choice(fld_nm, choice):
                            choice = None
                    if choice is not None:
                        has_docs = True
                        aggr_nm = flds_int.get_db_name(fld_nm, choice)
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
