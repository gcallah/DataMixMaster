"""
This is our interface to our un region data.
We never expect our users to add or delete regions,
so we make no provisions for that.
"""
import backendcore.data.db_connect as dbc
from data.collection import needs_collection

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
    return needs_collection(fn, globals(), REG_CACHE_NM, UN_REGION_DB,
                            UN_REGION_COLLECT, key_fld=UN_REGION_CODE,
                            sort_fld=UN_REGION_NM)


@needs_reg_cache
def fetch_list():
    """
    Fetch all regions: returns a list
    """
    global reg_cache
    return reg_cache.fetch_list()


@needs_reg_cache
def fetch_dict():
    global reg_cache
    return reg_cache.fetch_dict()


@needs_reg_cache
def get_choices():
    global reg_cache
    return reg_cache.get_choices()


def fetch_codes():
    """
    Fetch all region codes
    """
    choices = get_choices()
    return list(choices.keys())


"""
Right now add and del un regions are only used by tests, and
so don't need tests themselves.
"""
TEST_REGION_CODE = 'GC'

TEST_REGION = {
    UN_REGION_NM: TEST_REGION_CODE,
}


@needs_reg_cache
def add(region_dict):
    global reg_cache
    return reg_cache.add(region_dict)


@needs_reg_cache
def delete(reg_code):
    global reg_cache
    return reg_cache.delete(reg_code)


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of un region data module.")
    print(f'{fetch_list()=}')


if __name__ == '__main__':
    main()
