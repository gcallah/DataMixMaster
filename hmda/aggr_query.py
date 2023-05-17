import data.db_connect as dbc
import hmda.state_query_form as sqf
import hmda.flds_descrs as fldsd
import hmda.flds_interface as fldsi
import hmda.utils.load_aggrs as ld_agr
import hmda.utils.load_nat_aggrs as ld_n_agr

AGGR_COLLECTION = 'aggregates'

TEST_STATE = ["AL"]
TEST_FLDS = [fldsd.ACTION, fldsd.PURCH_TYPE]

TEST_AGGRS = [
    {
        'year': '2018',
        'state': 'NY',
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
        'year': '2019',
        'state': 'NY',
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
        'year': '2018',
        'state': 'TX',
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
        'year': '2019',
        'state': 'TX',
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


EXCLUDE_FLDS = [fldsd.STATE, fldsd.YEAR, fldsd.CENSUS_TRACT]


def get_aggr_flds():
    aggr_flds = []
    for fld_nm in sqf.get_fld_names():
        if fld_nm not in EXCLUDE_FLDS:
            aggr_flds.append(fld_nm)
    return aggr_flds


def fetch_aggrs(flds: list, nation: bool = True, states: list = None) -> list:
    """
    We should cut this over to use the db!
    More geo specs coming!
    """

    dbc.connectDB()
    proj_flds = []
    filters = []

    states_filter = {ld_agr.STATE: {'$exists': False}}
    national_filter = {ld_n_agr.COUNTRY: {'$exists': False}}

    if (len(flds) > 0):
        proj_flds = [ld_agr.STATE, ld_agr.YEAR]
        for field in flds:
            proj_flds.extend(fldsi.get_all_col_hdr(field))

    if (states is not None and len(states) > 0):
        states_filter = {ld_agr.STATE: {'$in': states}}

    if (nation == 'true' or nation is True):
        national_filter = {ld_n_agr.COUNTRY: {'$exists': True}}

    filters = {'$or': [national_filter, states_filter]}

    return dbc.select(db_nm=dbc.HMDA_DB, collect_nm=AGGR_COLLECTION,
                      filters=filters,
                      proj=proj_flds, no_id=True)


def main():
    print(fetch_aggrs(flds=get_aggr_flds(), states="AL"))


if __name__ == '__main__':
    main()
