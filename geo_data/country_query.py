"""
This is our interface to our countries data.
We never expect our users to add or delete countries (unless
Putin signs up!) so we make no provisions for that.
"""
import backendcore.data.db_connect as dbc
from backendcore.data.caching import needs_cache, get_cache

from common.api_consts import CNTRY_CODE, CNTRY_CODE2, CNTRY_NM

import geo_data.un_subregion_fields as usf

SUCCESS = 0
CNTRY_DOESNT_EXIST = -2

CNTRY_DB = dbc.GEO_DB
CNTRY_COLLECT = 'UNCountries'

TEST_CNTRY_CODE = 'FDN'
TEST_SUBREGION = 'EEUROPE'

TEST_COUNTRY = {
    CNTRY_CODE: TEST_CNTRY_CODE,
    CNTRY_NM: 'Freedonia',
    CNTRY_CODE2: 'FD',
    usf.UN_SUBREGION: TEST_SUBREGION,
}


def needs_cntry_cache(fn):
    """
    Should be used to decorate any function that uses datacollection methods.
    """
    return needs_cache(fn, CNTRY_COLLECT, CNTRY_DB, CNTRY_COLLECT,
                       key_fld=CNTRY_CODE)


@needs_cntry_cache
def fetch_list():
    """
    Fetch all countries: returns a list.
    """
    return get_cache(CNTRY_COLLECT).fetch_list()


@needs_cntry_cache
def fetch_dict():
    """
    Sometimes it is more convenient to have a dictionary
    than a list!
    """
    return get_cache(CNTRY_COLLECT).fetch_dict()


@needs_cntry_cache
def fetch_by_subregion(subreg: str) -> dict:
    return get_cache(CNTRY_COLLECT).fetch_by_fld_val(usf.UN_SUBREGION, subreg)


@needs_cntry_cache
def get_choices() -> dict:
    return get_cache(CNTRY_COLLECT).get_choices()


@needs_cntry_cache
def exists(code: str) -> bool:
    return get_cache(CNTRY_COLLECT).exists(code)


"""
Right now add and delete country are only used by tests, and
so don't need tests themselves.
"""


@needs_cntry_cache
def add(cntry):
    return get_cache(CNTRY_COLLECT).add(cntry)


@needs_cntry_cache
def delete(cntry):
    return get_cache(CNTRY_COLLECT).delete(cntry)


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of country data module.")
    print('\n***************\n')
    print(f'{fetch_list()=}')
    print('\n***************\n')
    print(f'{fetch_dict()=}')
    print('\n***************\n')
    print(f'{get_choices()=}')


if __name__ == '__main__':
    main()
