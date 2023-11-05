import data.db_connect as dbc
from common.form_filler import (DISP_NAME)
import geo_data.division_query as divq
import geo_data.geo_entities as gutil
import geo_data.region_query as regq
from geo_data.region_consts import REGION_CODE

import hmda.flds_descrs as fldsd
import hmda.flds_interface as fldsi
import hmda.state_query_form as sqf
import hmda.utils.aggr_util_flds as agf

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


AGGR_NM = 'name'
AGGR_DATA = 'data'


GEO_LEVEL = 'code_type'
CODE = 'code'


def update_to_md(aggrs, origin):
    for aggr in aggrs:
        st = aggr[CODE]
        for year in aggr[AGGR_DATA]:
            year_val = year[fldsd.YEAR]
            for fld in year:
                if (fldsi.is_bucketed_aggr(fld) and
                   aggr[GEO_LEVEL] == agf.STATE):
                    vals = fldsi.col_hdr_rev_lookup(fld)
                    value = year[fld]
                    fld_nm = vals[fldsi.REV_FLD_NM]
                    fld_val = vals[fldsi.REV_FLD_VAL]
                    link = f'{origin}/HMDA/Raw/results?{fldsd.STATE}={st}' \
                           f'&{fldsd.YEAR}={year_val}&{fld_nm}={fld_val}'
                    year[fld] = f'[{value}]({link})'
    return aggrs


def fetch_geo_group_docs(sub_groups, code, proj_flds, naming_func):
    """
    Creates the geo_group dictionary that contains its name, as well as its
    list of dictionaries of values. Each dictionary represents a single year.
    """
    aggr = []

    for sub_group in sub_groups:
        fltr = {code: sub_group}
        docs = dbc.select(db_nm=dbc.HMDA_DB, collect_nm=AGGR_COLLECTION,
                          filters=fltr, proj=proj_flds, no_id=True)
        name = naming_func(sub_group)
        for year in docs:
            flds_to_update = {}
            for field in year:
                col_hdr = fldsi.get_col_hdr_from_db_nm(field)
                if (col_hdr is not field):
                    flds_to_update[field] = col_hdr
            for fld in flds_to_update:
                col_hdr = flds_to_update[fld]
                year[col_hdr] = year[fld]
                year.pop(fld)
        aggr.append({AGGR_NM: name, GEO_LEVEL: gutil.get_lvl_from_code(code),
                     CODE: sub_group, AGGR_DATA: docs})

    return aggr


def fetch_aggr_data(flds: list, states: list = None, nation: bool = False,
                    regions: list = None, divisions: list = None) -> list:
    """
    Updating the aggregate format to match the form/field/data format of
    geo data
    """
    dbc.connectDB()

    temp_def = 'default'

    if temp_def in regions:
        regions.remove(temp_def)
    if temp_def in divisions:
        divisions.remove(temp_def)
    if temp_def in states:
        states.remove(temp_def)

    proj_flds = [fldsd.YEAR]
    for field in flds:
        proj_flds.extend(fldsi.get_all_db_name(field))

    def state_naming(st): return st
    state_aggr = fetch_geo_group_docs(states, fldsd.STATE,
                                      proj_flds, state_naming)

    nations = []
    if nation in [True, 'true']:
        nations = [agf.US]

    def nat_naming(x): return agf.US
    nat_aggr = fetch_geo_group_docs(nations, fldsd.COUNTRY, proj_flds,
                                    nat_naming)

    def reg_naming(reg): return regq.get_choices()[reg] + ' ' + agf.REG_DISP
    reg_aggr = fetch_geo_group_docs(regions, REGION_CODE,
                                    proj_flds, reg_naming)

    def div_naming(div): return divq.get_choices()[div] + ' ' + agf.DIV_DISP
    div_aggr = fetch_geo_group_docs(divisions, agf.DIV_CODE,
                                    proj_flds, div_naming)

    aggregates = nat_aggr + reg_aggr + div_aggr + state_aggr
    return aggregates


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
                     REGION_CODE]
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

    region_docs = get_geo_group_docs(region, REGION_CODE, proj_flds)
    for doc in region_docs:
        curr_code = doc[REGION_CODE]
        curr_code = regq.get_choices()[curr_code]
        doc[REGION_CODE] = curr_code + " " + agf.REG_DISP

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
    print(divq.get_choices())


if __name__ == '__main__':
    main()
