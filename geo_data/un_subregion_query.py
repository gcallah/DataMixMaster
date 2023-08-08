"""
This is our interface to our UN Subregion data.
We never expect our users to add or delete Subregions,
so we make no provisions for that.
"""
import data.db_connect as dbc
import data.query as qry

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


def fetch_dict(region=None):
    regions = fetch_list(region)
    return qry.list_to_dict(UN_SUB_REG_CODE, regions)


def get_choices(region=None):
    choices = {}
    regs = fetch_dict(region)
    for reg in regs:
        choices[reg] = regs[reg][UN_SUB_REG_NM]
    return choices


"""
Right now add and del msa are only used by tests, and
so don't need tests themselves.
"""
TEST_SUBREGION_CODE = 'GC'

TEST_SUBREGION = {
    UN_SUB_REG_CODE: TEST_SUBREGION_CODE,
    UN_SUB_REG_NM: 'Gene Callahan SubRegion',
    UN_REGION: '[Region]()',
}


def add(subregion_dict):
    db_nm = dbc.setup_connection(SUB_REG_DB)
    return dbc.insert_doc(db_nm, SUB_REG_COLLECT, subregion_dict)


def delete(subreg_code):
    db_nm = dbc.setup_connection(SUB_REG_DB)
    return dbc.del_one(db_nm, SUB_REG_COLLECT, {UN_SUB_REG_CODE: subreg_code})


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of un subregion data module.")
    print(f'{fetch_list()=}')


if __name__ == '__main__':
    main()
