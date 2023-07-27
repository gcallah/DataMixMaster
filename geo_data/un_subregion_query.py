"""
This is our interface to our msa data.
We never expect our users to add or delete msa,
so we make no provisions for that.
"""
import data.db_connect as dbc

from geo_data.un_region_fields import (UN_REGION)
from geo_data.un_subregion_fields import (
    UN_SUB_REG_CODE,
    UN_SUB_REG_NM,
)


SUCCESS = 0
REGION_DOESNT_EXIST = -2

SUB_REG_DB = dbc.GEO_DB
SUB_REG_COLLECT = 'UNSubRegions'


def fetch_map(region=None):
    """
    Fetch all regions: returns a list
    """
    db_nm = dbc.setup_connection(SUB_REG_DB)
    filters = {}
    if region:
        filters = {UN_REGION: region}
    return dbc.select(db_nm, SUB_REG_COLLECT, no_id=True, filters=filters,
                      sort=dbc.ASC, sort_fld=UN_SUB_REG_NM)


def fetch_list(region=None):
    """
    Fetch all regions: returns a list
    """
    db_nm = dbc.setup_connection(SUB_REG_DB)
    filters = {}
    if region:
        filters = {UN_REGION: region}
    return dbc.select(db_nm, SUB_REG_COLLECT, no_id=True, filters=filters,
                         sort=dbc.ASC, sort_fld=UN_SUB_REG_NM)


def fetch_dict(region):
    regions = fetch_list(region)
    return dbc.list_to_dict(UN_SUB_REG_CODE, regions)


def get_choices():
    choices = {}
    regs = fetch_dict()
    for reg in regs:
        choices[reg] = regs[reg][UN_SUB_REG_NM]
    return choices


"""
Right now add and del msa are only used by tests, and
so don't need tests themselves.
"""
TEST_REGION_CODE = 'GC'

TEST_REGION = {
    UN_SUB_REG_CODE: TEST_REGION_CODE,
    UN_SUB_REG_NM: 'Gene Callahan SubRegion',
    UN_REGION: '[Region]()',
}


def add_reg(region_dict):
    db_nm = dbc.setup_connection(SUB_REG_DB)
    return dbc.insert_doc(db_nm, SUB_REG_COLLECT, region_dict)


def del_reg(reg_code):
    db_nm = dbc.setup_connection(SUB_REG_DB)
    return dbc.del_one(db_nm, SUB_REG_COLLECT, {UN_SUB_REG_CODE: reg_code})


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of un subregion data module.")
    print(f'{fetch_list()=}')


if __name__ == '__main__':
    main()
