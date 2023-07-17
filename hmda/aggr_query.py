import data.db_connect as dbc
from common.form_filler import (DISP_NAME)
import geo_data.division_query as divq
import geo_data.region_query as regq

import hmda.flds_descrs as fldsd
import hmda.flds_interface as fldsi
import hmda.state_query_form as sqf
import hmda.utils.aggr_flds as agf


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


def get_geo_group_docs(group, group_code, proj_flds):
    group_docs = []
    if (group in ['True', 'true', True]):
        group_filter = dbc.create_exists_filter(group_code,
                                                predicate=group)
        group_docs = dbc.select(db_nm=dbc.HMDA_DB,
                                collect_nm=AGGR_COLLECTION,
                                filters=group_filter,
                                proj=proj_flds, no_id=True)
    return group_docs


def fetch_aggrs(flds: list, states: list = None, nation: bool = False,
                region: bool = False, division: bool = False) -> list:
    """
    More geo specs coming!
    We are taking out the national filter for the moment.
    """
    dbc.connectDB()
    proj_flds = []
    docs = []
    states_docs = []

    if (len(flds) > 0):
        proj_flds = [fldsd.STATE,
                     fldsd.YEAR,
                     fldsd.COUNTRY,
                     agf.DIV_CODE,
                     agf.REG_CODE]
        for field in flds:
            proj_flds.extend(fldsi.get_all_col_hdr(field))

    if (states is not None and len(states) > 0):
        states_filter = dbc.create_in_filter(fldsd.STATE, states)
        states_docs = dbc.select(db_nm=dbc.HMDA_DB, collect_nm=AGGR_COLLECTION,
                                 filters=states_filter,
                                 proj=proj_flds, no_id=True)

    # NOTE: Nation search must be done seperately in order to control the
    # order in which values are returned

    national_docs = get_geo_group_docs(nation, fldsd.COUNTRY, proj_flds)

    division_docs = get_geo_group_docs(division, agf.DIV_CODE, proj_flds)
    for doc in division_docs:
        curr_code = doc[agf.DIV_CODE]
        curr_code = divq.get_choices()[curr_code]
        doc[agf.DIV_CODE] = curr_code + " " + agf.DIV_DISP

    region_docs = get_geo_group_docs(region, agf.REG_CODE, proj_flds)
    for doc in region_docs:
        curr_code = doc[agf.REG_CODE]
        curr_code = regq.get_choices()[curr_code]
        doc[agf.REG_CODE] = curr_code + " " + agf.REG_DISP

    docs = national_docs + region_docs + division_docs + states_docs

    # This is a kludgy fix to replace non bucketed aggregates with their
    # display name, instead of their actual key name in the database.
    # This is due to a discrepency in how we generate names for the bucketed
    # values. May need to update naming conventions for aggregates
    for doc in docs:
        fields_to_update = []

        for field in doc:
            if ((field in fldsd.HMDA_FIELDS) and (field != fldsd.YEAR) and
               (field != fldsd.STATE)):
                fields_to_update.append(field)

        for field in fields_to_update:
            val = doc[field]
            key = fldsd.HMDA_FIELDS[field][DISP_NAME]
            doc.pop(field)
            doc[key] = val

    return docs


def main():
    print(fetch_aggrs(flds=get_aggr_flds(), states="AL"))


if __name__ == '__main__':
    main()
