import os

import data.db_connect as dbc

import hmda.state_query_form as sqf
import hmda.fields_descr as flds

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


def fetch_aggrs(flds: list, nation: bool = True, states: list = None) -> list:
    """
    More geo specs coming!
    """
    return TEST_AGGRS


def main():
    print(get_aggr_flds())


if __name__ == '__main__':
    main()


def create_aggrs():
    """
    Stuff will go here
    """
    # TESTING FOR NOW :)
    os.environ["MONGO_LOCAL"] = "1"
    client = dbc.connectDB()
    print(client)
    states = ["AL", "KY", "ND"]
    years = [2018, 2019]

    # fields = get_aggr_flds()
    # TEMPORARY CONST:
    fields = ['action_taken_1', 'action_taken_2',
              'action_taken_3', 'action_taken_4',
              'action_taken_5', 'action_taken_6',
              'action_taken_7', 'action_taken_8']
    fields_dict = {}
    for field in fields:
        fields_dict[field] = 0

    for state in states:
        for year in years:
            aggr_vals = {'date': year, 'region': state}
            aggr_vals.update(fields_dict)
            docs = dbc.select(db_nm=dbc.HMDA_DB, collect_nm=state,
                              filters={"activity_year": year})
            for doc in docs:
                # TEMP KLUDGE
                aggr_name = 'action_taken_' + str(doc['action_taken'])
                aggr_vals[aggr_name] += 1

            print(aggr_vals)
            print(dbc.insert_doc(db_nm=dbc.HMDA_DB, collect_nm="aggregates",
                                 doc=aggr_vals))

    return True
