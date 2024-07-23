"""
This is our interface to our UN Subregion data.
We never expect our users to add or delete Subregions,
so we make no provisions for that.
"""
import backendcore.data.db_connect as dbc
from backendcore.data.caching import needs_cache, get_cache

from geo_data.un_region_consts import UN_REGION
from geo_data.un_subregion_fields import (
    UN_SUB_REG_CODE,
    UN_SUB_REG_NM,
)
from geo_data.un_subregion_consts import SUB_REG_COLLECT


SUCCESS = 0
REGION_DOESNT_EXIST = -2

SUB_REG_DB = dbc.GEO_DB


def needs_subreg_cache(fn):
    """
    Should be used to decorate any function that uses datacollection methods.
    """
    return needs_cache(fn, SUB_REG_COLLECT, SUB_REG_DB, SUB_REG_COLLECT,
                       key_fld=UN_SUB_REG_CODE, sort_fld=UN_SUB_REG_NM)


@needs_subreg_cache
def fetch_list():
    """
    Fetch all subregions: returns a list
    """
    return get_cache(SUB_REG_COLLECT).fetch_list()


@needs_subreg_cache
def fetch_dict():
    return get_cache(SUB_REG_COLLECT).fetch_dict()


@needs_subreg_cache
def fetch_by_region(reg: str):
    """
    Fetch subregions by region.
    """
    if reg:
        return get_cache(SUB_REG_COLLECT).fetch_by_fld_val(UN_REGION, reg)
    else:
        return fetch_dict()


@needs_subreg_cache
def get_choices():
    return get_cache(SUB_REG_COLLECT).get_choices()


"""
Right now add and del msa are only used by tests, and
so don't need tests themselves.
"""
TEST_SUBREGION_CODE = 'GC'
TEST_REGION = 'RegionA'

TEST_SUBREGION = {
    UN_SUB_REG_CODE: TEST_SUBREGION_CODE,
    UN_SUB_REG_NM: 'Gene Callahan SubRegion',
    UN_REGION: TEST_REGION,
}


@needs_subreg_cache
def add(subreg_dict):
    return get_cache(SUB_REG_COLLECT).add(subreg_dict)


@needs_subreg_cache
def delete(subreg_code):
    return get_cache(SUB_REG_COLLECT).delete(subreg_code)


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of un subregion data module.")
    print(f'{fetch_dict()=}')


if __name__ == '__main__':
    main()
