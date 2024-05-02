"""
This is our interface to our countries data.
We never expect our users to add or delete countries (unless
Putin signs up!) so we make no provisions for that.
"""
import backendcore.data.db_connect as dbc
from common.api_consts import CNTRY_CODE, CNTRY_CODE2, CNTRY_NM
from data.collection import needs_collection
import data.query as qry


import geo_data.un_subregion_fields as unsrflds

SUCCESS = 0
CNTRY_DOESNT_EXIST = -2

CNTRY_DB = dbc.GEO_DB
CNTRY_COLLECT = 'UNCountries'

TEST_CNTRY_CODE = 'FDN'

TEST_COUNTRY = {
    CNTRY_CODE: TEST_CNTRY_CODE,
    CNTRY_NM: 'Freedonia',
    CNTRY_CODE2: 'FD',
}


cntry_cache = None
CNTRY_CACHE_NM = 'cntry_cache'
choices = None


def needs_cntry_cache(fn):
    """
    Should be used to decorate any function that uses datacollection methods.
    """
    return needs_collection(fn, globals(), CNTRY_CACHE_NM, CNTRY_DB,
                            CNTRY_COLLECT, key_fld=CNTRY_CODE)


@needs_cntry_cache
def fetch_list():
    """
    Fetch all countries: returns a list.
    """
    global cntry_cache
    return cntry_cache.fetch_list()


@needs_cntry_cache
def fetch_dict():
    """
    Sometimes it is more convenient to have a dictionary
    than a list!
    """
    global cntry_cache
    return cntry_cache.fetch_dict()


def fetch_by_code(code: str) -> dict:
    cntrs = fetch_dict()
    if code is not None:
        return qry.fetch_by_fld_val(unsrflds.UN_SUBREGION, code, cntrs)
    else:
        return cntrs


@needs_cntry_cache
def get_choices() -> dict:
    global cntry_cache
    return cntry_cache.get_choices()


@needs_cntry_cache
def exists(code: str) -> bool:
    global cntry_cache
    return cntry_cache.exists(code)


def country_exists(code: str) -> bool:
    """
    For backwards compatibility.
    """
    return exists(code)


"""
Right now add and delete country are only used by tests, and
so don't need tests themselves.
"""


@needs_cntry_cache
def add(cntry):
    global cntry_cache
    return cntry_cache.add(cntry)


@needs_cntry_cache
def delete(cntry):
    global cntry_cache
    return cntry_cache.delete(cntry)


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
