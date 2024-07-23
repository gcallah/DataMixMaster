"""
This is our interface to our census tract data.
"""

import backendcore.data.db_connect as dbc
from backendcore.data.caching import needs_cache, get_cache

from geo_data.census_tract_fields import (
    CENSUS_TRACT,
    COUNTY_CODE,
)

SUCCESS = 0
CTRACT_DOESNT_EXIST = -2

CTRACT_DB = dbc.GEO_DB
CTRACT_COLLECT = 'USCensusTracts'

ctract_cache = None
CTRACT_CACHE_NM = 'ctract_cache'


def needs_ctract_cache(fn):
    """
    Should be used to decorate any function that uses data cache methods.
    """
    return needs_cache(fn, CTRACT_COLLECT, CTRACT_DB,
                       CTRACT_COLLECT, key_fld=CENSUS_TRACT,
                       sort_order=dbc.NO_SORT)


@needs_ctract_cache
def fetch_list():
    """
    Fetch all census tracts: returns a list
    """
    return get_cache(CTRACT_COLLECT).fetch_list()


@needs_ctract_cache
def fetch_dict():
    return get_cache(CTRACT_COLLECT).fetch_dict()


@needs_ctract_cache
def fetch_by_county(county_code):
    return get_cache(CTRACT_COLLECT).fetch_by_fld_val(COUNTY_CODE, county_code)


@needs_ctract_cache
def fetch_by_code(code):
    return get_cache(CTRACT_COLLECT).fetch_by_key(code)


@needs_ctract_cache
def get_codes():
    return get_cache(CTRACT_COLLECT).fetch_keys()


"""
Right now add and del are only used by tests, and
so don't need tests themselves.
"""
TEST_CTRACT_CODE = '01009050200'
TEST_COUNTY_CODE = '01009'

TEST_CTRACT = {
    CENSUS_TRACT: TEST_CTRACT_CODE,
    COUNTY_CODE: TEST_COUNTY_CODE,
}


@needs_ctract_cache
def add(ctract_dict):
    return get_cache(CTRACT_COLLECT).add(ctract_dict)


@needs_ctract_cache
def delete(ctract):
    return get_cache(CTRACT_COLLECT).delete(ctract)


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of census tract data module.")
    print(f'{get_codes()=}')


if __name__ == '__main__':
    main()
