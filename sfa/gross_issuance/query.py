"""
This is our interface to some gross_issuance data.
"""
from backendcore.data.caching import needs_cache, get_cache

from sfa.gross_issuance.fields import (
    CODE,
    NAME,
)

DB = 'testDB'  # dbc.someDB
COLLECT = 'Gross_issuance'


def needs_gross_issuance_cache(fn):
    """
    Should be used to decorate any function that uses datacollection methods.
    """
    return needs_cache(fn, COLLECT, DB, COLLECT, key_fld=CODE)


def is_valid(code):
    gross_issuance = fetch_dict()
    return code in gross_issuance


@needs_gross_issuance_cache
def fetch_list():
    """
    Fetch all sfa.gross_issuance: returns a list
    """
    return get_cache(COLLECT).fetch_list()


@needs_gross_issuance_cache
def fetch_dict():
    return get_cache(COLLECT).fetch_dict()


@needs_gross_issuance_cache
def get_choices():
    return get_cache(COLLECT).get_choices()


def fetch_codes():
    """
    Fetch all gross_issuance codes
    """
    choices = get_choices()
    return list(choices.keys())


@needs_gross_issuance_cache
def fetch_by_key(term):
    """
    Get a single entry by term.
    """
    return get_cache(COLLECT).fetch_by_key(term)


TEST_CODE = 'GC'

TEST_SAMPLE = {
    CODE: TEST_CODE,
    NAME: 'Region du Callahan le Magnifique',
}


@needs_gross_issuance_cache
def add(gross_issuance_dict):
    return get_cache(COLLECT).add(gross_issuance_dict)


@needs_gross_issuance_cache
def delete(reg_code):
    return get_cache(COLLECT).delete(reg_code)


@needs_gross_issuance_cache
def update(code, update_dict):
    return get_cache(COLLECT).update(code, update_dict)


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of gross_issuance data module.")
    print(f'{get_choices()=}')


if __name__ == '__main__':
    main()
