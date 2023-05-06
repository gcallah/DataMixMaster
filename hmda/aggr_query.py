import os

import data.db_connect as dbc

import hmda.state_query_form as sqf
import hmda.flds_descrs as flds
import hmda.flds_interface as flds_int

HMDA_DB = dbc.HMDA_DB
REGIONS = 'regions'

TEST_FLDS = [flds.ACTION, flds.PURCH_TYPE]

TEST_AGGRS = [
    {
        'date': '2018',
        'region': 'NY',
        'Action Taken: Loan originated': 5245,
        'Action Taken: Application approved but not accepted': 6723,
        'Action Taken: Application denied': 12478,
        'Action Taken: Application withdrawn by applicant': 4345,
        'Purchase Type: Not applicable': 4823,
        'Purchase Type: Fannie Mae': 32299,
        'Purchase Type: Ginnie Mae': 1749,
        'Purchase Type: Freddie Mac': 1499,
    },
    {
        'date': '2019',
        'region': 'NY',
        'Action Taken: Loan originated': 1723,
        'Action Taken: Application approved but not accepted': 5923,
        'Action Taken: Application denied': 5923,
        'Action Taken: Application withdrawn by applicant': 8345,
        'Purchase Type: Not applicable': 6345,
        'Purchase Type: Fannie Mae': 7845,
        'Purchase Type: Ginnie Mae': 7345,
        'Purchase Type: Freddie Mac': 7230,
    },
    {
        'date': '2018',
        'region': 'TX',
        'Action Taken: Loan originated': 3245,
        'Action Taken: Application approved but not accepted': 8723,
        'Action Taken: Application denied': 12499,
        'Action Taken: Application withdrawn by applicant': 7345,
        'Purchase Type: Not applicable': 9823,
        'Purchase Type: Fannie Mae': 36299,
        'Purchase Type: Ginnie Mae': 7749,
        'Purchase Type: Freddie Mac': 2499,
    },
    {
        'date': '2019',
        'region': 'TX',
        'Action Taken: Loan originated': 8723,
        'Action Taken: Application approved but not accepted': 9923,
        'Action Taken: Application denied': 9923,
        'Action Taken: Application withdrawn by applicant': 3345,
        'Purchase Type: Not applicable': 3345,
        'Purchase Type: Fannie Mae': 99991,
        'Purchase Type: Ginnie Mae': 2345,
        'Purchase Type: Freddie Mac': 8230,
    },
]


EXCLUDE_FLDS = [flds.STATE, flds.YEAR]


def get_aggr_flds():
    aggr_flds = []
    for fld_nm in sqf.get_fld_names():
        if fld_nm not in EXCLUDE_FLDS:
            aggr_flds.append(fld_nm)
    return aggr_flds


def get_aggr_dict():
    fields = {}
    for fld_nm in get_aggr_flds():
        for choice in flds_int.get_choices(fld_nm):
            fields.update({f'{flds_int.get_col_hdr_nm(fld_nm, choice)}': 0})
    return fields


def fetch_aggrs(flds: list, nation: bool = True, states: list = None) -> list:
    """
    More geo specs coming!
    """
    return TEST_AGGRS


def create_aggrs():
    """
    Stuff will go here
    """
    # TESTING FOR NOW :)
    os.environ["MONGO_LOCAL"] = "1"
    client = dbc.connectDB()
    print(client)
    states = ["WI"]
    years = [2018]
    LIMIT = 100000

    fields_dict = get_aggr_dict()

    for state in states:
        for year in years:
            aggr_vals = {'date': year, 'region': state}
            aggr_vals.update(fields_dict)
            docs = dbc.select(db_nm=dbc.HMDA_DB, collect_nm=state,
                              filters={"activity_year": year}, limit=LIMIT)

            for doc in docs:
                for fld_nm in get_aggr_flds():
                    full_fld_nm = flds_int.get_disp_name(fld_nm)
                    choice = doc[fld_nm]
                    if (flds_int.is_range_fld(fld_nm)):
                        range_choice = flds_int.get_range_choice(
                                fld_nm, choice)
                        if (range_choice is not None):
                            aggr_nm = (full_fld_nm + ': ' +
                                       flds_int.get_choice(
                                        fld_nm, range_choice)['description'])
                    else:
                        aggr_nm = (full_fld_nm + ': ' +
                                   flds_int.get_choice(
                                    fld_nm, choice)['description'])

                    aggr_vals[aggr_nm] += 1

            dbc.insert_doc(db_nm=dbc.HMDA_DB, collect_nm="aggregates",
                           doc=aggr_vals)
            print(f'Successfully inserted aggregate for {state} in {year}')

    return True


def main():
    create_aggrs()
    # print(get_aggr_dict())


if __name__ == '__main__':
    main()
