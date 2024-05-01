"""
This is our interface to our census tract data.
"""
from functools import wraps

import backendcore.data.db_connect as dbc
from data.collection import needs_collection
import data.query as qry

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
    Should be used to decorate any function that uses datacollection methods.
    """
    return needs_collection(fn, globals(), CTRACT_CACHE_NM, CTRACT_DB,
                            CTRACT_COLLECT, key_fld=CENSUS_TRACT)


@needs_ctract_cache
def fetch_list():
    """
    Fetch all census tracts: returns a list
    """
    global ctract_cache
    return ctract_cache.fetch_list()


@needs_ctract_cache
def fetch_dict():
    global ctract_cache
    return ctract_cache.fetch_dict()


def fetch_by_county(county_code):
    return qry.fetch_by_fld_val(COUNTY_CODE, county_code, fetch_dict())


@needs_ctract_cache
def fetch_by_code(code):
    global ctract_cache
    return ctract_cache.fetch_by_key(code)


def get_codes():
    ctracts = fetch_dict()
    return list(ctracts.keys())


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
    global ctract_cache
    return ctract_cache.add(ctract_dict)


@needs_ctract_cache
def delete(ctract):
    global ctract_cache
    return ctract_cache.delete(ctract)


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of census tract data module.")
    print(f'{get_codes()=}')


if __name__ == '__main__':
    main()
