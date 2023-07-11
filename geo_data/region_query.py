"""
This is our interface to our msa data.
We never expect our users to add or delete msa,
so we make no provisions for that.
"""
import data.db_connect as dbc

from geo_data.region_fields import (
    DIV_LINK,
    REGION_CODE,
    REGION_NM,
)

SUCCESS = 0
REGION_DOESNT_EXIST = -2

REGION_DB = dbc.GEO_DB
REGION_COLLECT = 'USRegions'


def fetch_regions():
    """
    Fetch all regions: returns a list
    """
    db_nm = dbc.setup_connection(REGION_DB)
    return dbc.fetch_all(db_nm, REGION_COLLECT, no_id=True,
                         sort=dbc.ASC, sort_fld=REGION_NM)

def fetch_region_codes():
    """
    Fetch all region codes
    """
    db_nm = dbc.setup_connection(REGION_DB)
    proj = {REGION_CODE: 1}
    docs = dbc.select(db_nm, REGION_COLLECT, proj=proj, no_id=True,
                      sort=dbc.ASC, sort_fld=REGION_NM)
    ret_array = []

    for doc in docs:
        ret_array.append(doc[REGION_CODE])

    return ret_array


def fetch_dict():
    regions = fetch_regions()
    return dbc.list_to_dict(REGION_CODE, regions)


def get_choices():
    choices = {}
    regs = fetch_dict()
    for reg in regs:
        choices[reg] = regs[reg][REGION_NM]
    return choices


"""
Right now add and del msa are only used by tests, and
so don't need tests themselves.
"""
TEST_REGION_CODE = 'GC'

TEST_REGION = {
    REGION_CODE: TEST_REGION_CODE,
    REGION_NM: 'Gene Callahan Region',
    DIV_LINK: '[Divisions]()',
}


def add_reg(region_dict):
    db_nm = dbc.setup_connection(REGION_DB)
    return dbc.insert_doc(db_nm, REGION_COLLECT, region_dict)


def del_reg(reg_code):
    db_nm = dbc.setup_connection(REGION_DB)
    return dbc.del_one(db_nm, REGION_COLLECT, {REGION_CODE: reg_code})


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of msa data module.")
    print(f'{fetch_regions()=}')


if __name__ == '__main__':
    main()
