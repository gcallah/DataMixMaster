"""
This is our interface to our msa data.
We never expect our users to add or delete msa,
so we make no provisions for that.
"""
import backendcore.data.db_connect as dbc
from backendcore.data.caching import needs_cache, get_cache

from geo_data.division_fields import (
    DIV_CODE,
    DIV_NM,
    REGION,
    STATE_LINK,
)

SUCCESS = 0
DIV_DOESNT_EXIST = -2

DIV_DB = dbc.GEO_DB
DIV_COLLECT = 'USDivisions'


def needs_div_cache(fn):
    """
    Should be used to decorate any function that uses datacollection methods.
    """
    return needs_cache(fn, DIV_COLLECT, DIV_DB,
                       DIV_COLLECT, key_fld=DIV_CODE)


def is_valid(code):
    divisions = fetch_dict()
    return code in divisions


@needs_div_cache
def fetch_list():
    """
    Fetch all US divisions: returns a list
    """
    return get_cache(DIV_COLLECT).fetch_list()


@needs_div_cache
def fetch_dict():
    return get_cache(DIV_COLLECT).fetch_dict()


@needs_div_cache
def fetch_by_region(region):
    """
    Fetch divisions: returns a list
    """
    return get_cache(DIV_COLLECT).fetch_by_fld_val(REGION, region)


@needs_div_cache
def fetch_codes():
    """
    Fetch all division codes
    """
    return get_cache(DIV_COLLECT).fetch_keys()


@needs_div_cache
def fetch_by_code(div_code: str) -> dict:
    return get_cache(DIV_COLLECT).fetch_by_key(div_code)


@needs_div_cache
def get_choices():
    return get_cache(DIV_COLLECT).get_choices()


"""
Right now add and del div are only used by tests, and
so don't need tests themselves.
"""
TEST_DIV_CODE = 'KASDIV'
TEST_DIV_NM = 'Kris and Sam Division'
TEST_REGION = 'KA'

TEST_DIV = {
    DIV_CODE: TEST_DIV_CODE,
    DIV_NM: TEST_DIV_NM,
    REGION: TEST_REGION,
    STATE_LINK: '[Some link](https://somewhere.com)'
}


@needs_div_cache
def add_div(div_dict):
    return get_cache(DIV_COLLECT).add(div_dict)


@needs_div_cache
def del_div(div_code):
    return get_cache(DIV_COLLECT).delete(div_code)


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of msa data module.")
    print(f'{fetch_list()=}\n\n')
    print(f'{fetch_dict()}\n\n')
    print(f'{get_choices()=}\n\n')
    print(f'{fetch_by_code("NEWENG")=}')


if __name__ == '__main__':
    main()
