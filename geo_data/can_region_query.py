"""
This is our interface to our us region data.
We never expect our users to add or delete regions,
so we make no provisions for that.
"""
import backendcore.data.db_connect as dbc

from backendcore.data.caching import needs_cache, get_cache

from geo_data.can_region_fields import (
    PROV_LINK,
    REGION_CODE,
    REGION_NM,
)

SUCCESS = 0
REGION_DOESNT_EXIST = -2

REGION_DB = dbc.GEO_DB
REGION_COLLECT = 'CanRegions'


def needs_region_cache(fn):
    """
    Should be used to decorate any function that uses datacollection methods.
    """
    return needs_cache(fn, REGION_COLLECT, REGION_DB,
                       REGION_COLLECT, key_fld=REGION_CODE)


def is_valid(code):
    regions = fetch_dict()
    return code in regions


@needs_region_cache
def fetch_list():
    """
    Fetch all regions: returns a list
    """
    return get_cache(REGION_COLLECT).fetch_list()


@needs_region_cache
def fetch_dict():
    return get_cache(REGION_COLLECT).fetch_dict()


@needs_region_cache
def get_choices():
    return get_cache(REGION_COLLECT).get_choices()


def fetch_codes():
    """
    Fetch all region codes
    """
    choices = get_choices()
    return list(choices.keys())


"""
Right now add and del regions are only used by tests, and
so don't need tests themselves.
"""
TEST_REGION_CODE = 'GC'

TEST_REGION = {
    REGION_CODE: TEST_REGION_CODE,
    REGION_NM: 'Region du Callahan le Magnifique',
    PROV_LINK: '[Provinces]()',
}


@needs_region_cache
def add(region_dict):
    return get_cache(REGION_COLLECT).add(region_dict)


@needs_region_cache
def delete(reg_code):
    return get_cache(REGION_COLLECT).delete(reg_code)


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of us region data module.")
    print(f'{get_choices()=}')


if __name__ == '__main__':
    main()
