"""
This is our interface to our un region data.
We never expect our users to add or delete regions,
so we make no provisions for that.
"""
import backendcore.data.db_connect as dbc
from backendcore.data.caching import needs_cache, get_cache

from geo_data.un_region_fields import (
    UN_REGION_CODE,
    UN_REGION_NM,
)

SUCCESS = 0
REGION_DOESNT_EXIST = -2

UN_REGION_DB = dbc.GEO_DB
UN_REGION_COLLECT = 'UNRegions'

reg_cache = None
REG_CACHE_NM = 'reg_cache'


def needs_reg_cache(fn):
    """
    Should be used to decorate any function that uses datacollection methods.
    """
    return needs_cache(fn, UN_REGION_COLLECT, UN_REGION_DB, UN_REGION_COLLECT,
                       key_fld=UN_REGION_CODE, sort_fld=UN_REGION_NM)


@needs_reg_cache
def fetch_list():
    """
    Fetch all regions: returns a list
    """
    return get_cache(UN_REGION_COLLECT).fetch_list()


@needs_reg_cache
def fetch_dict():
    return get_cache(UN_REGION_COLLECT).fetch_dict()


@needs_reg_cache
def get_choices():
    return get_cache(UN_REGION_COLLECT).get_choices()


@needs_reg_cache
def fetch_codes():
    """
    Fetch all region codes
    """
    return get_cache(UN_REGION_COLLECT).fetch_keys()


"""
Right now add and del un regions are only used by tests, and
so don't need tests themselves.
"""
TEST_REGION_CODE = 'GC'

TEST_REGION = {
    UN_REGION_NM: TEST_REGION_CODE,
}


@needs_reg_cache
def add(reg_dict):
    return get_cache(UN_REGION_COLLECT).add(reg_dict)


@needs_reg_cache
def delete(reg_code):
    return get_cache(UN_REGION_COLLECT).delete(reg_code)


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of un region data module.")
    print(f'{fetch_list()=}')


if __name__ == '__main__':
    main()
