"""
This is our interface to our state data.
We never expect our users to add or delete state,
so we make no provisions for that.
"""
import backendcore.data.db_connect as dbc
from backendcore.data.caching import needs_cache, get_cache
import backendcore.data.query as qry

from geo_data.consts import (
    FIPS,
)
from geo_data.state_fields import (
    COUNTY_LINK,
    DIVISION,
    STATE_CODE,
    STATE_NM,
)

SUCCESS = 0
STATE_DOESNT_EXIST = -2

STATE_DB = dbc.GEO_DB
STATE_COLLECT = 'USStates'

TEST_DIV = 'OLIVIA'
TEST_STATE_CODE = 'XY'
TEST_STATE_NM = 'Xanadu'
TEST_FIPS = '99'

TEST_STATE = {
    STATE_CODE: TEST_STATE_CODE,
    STATE_NM: TEST_STATE_NM,
    FIPS: TEST_FIPS,
    DIVISION: TEST_DIV,
    COUNTY_LINK: '[Some link](https://somewhere.com)'
}


def needs_state_cache(fn):
    """
    Should be used to decorate any function that uses datacollection methods.
    """
    return needs_cache(fn, STATE_COLLECT, STATE_DB, STATE_COLLECT,
                       key_fld=STATE_CODE, sort_fld=STATE_NM)


@needs_state_cache
def is_valid(code):
    return get_cache(STATE_COLLECT).exists(code)


@needs_state_cache
def fetch_list():
    """
    Fetch all states: returns a list.
    """
    return get_cache(STATE_COLLECT).fetch_list()


@needs_state_cache
def fetch_dict():
    """
    Sometimes it is more convenient to have a dictionary
    than a list!
    """
    return get_cache(STATE_COLLECT).fetch_dict()


@needs_state_cache
def fetch_by_div(div: str) -> dict:
    return get_cache(STATE_COLLECT).fetch_by_fld_val(DIVISION, div)


@needs_state_cache
def fetch_codes(div=None) -> list:
    """
    Fetch all 2 letter states codes: returns a list.
    """
    if div is not None:
        return list(fetch_by_div(div).keys())
    else:
        return get_cache(STATE_COLLECT).fetch_keys()


def get_fips():
    fips = []
    states = fetch_list()
    for state in states:
        fips.append(state[FIPS])
    return fips


@needs_state_cache
def get_choices() -> dict:
    return get_cache(STATE_COLLECT).get_choices()


def get_choices_by_fips() -> dict:
    """
    Don't need to cache this: only used in bulk adder.
    """
    return qry.get_choices(fetch_list(), FIPS, STATE_NM)


def get_state_code_by_fips(fips: str) -> str:
    states = fetch_dict()
    for code in states:
        if states[code][FIPS] == fips:
            return code
    return None


def get_state_nm(code: str) -> str:
    states = get_choices()
    return states.get(code, None)


def get_code_from_nm(name_sought: str) -> str:
    for code, name in get_choices().items():
        if name == name_sought:
            return code
    return None


def exists(code):
    states = fetch_dict()
    return code in states


def state_exists(code):
    """
    For backwards compatibility.
    """
    return exists(code)


def fetch_by_code(code):
    states = fetch_dict()
    state = states.get(code, None)
    # Don't include link if fetching for a popup.
    if state:
        del state[COUNTY_LINK]
    return state


"""
Right now add and del state are only used by tests, and
so don't need tests themselves.
"""


@needs_state_cache
def clear_cache():
    return get_cache(STATE_COLLECT).clear_collection()


@needs_state_cache
def add(state):
    return get_cache(STATE_COLLECT).add(state)


@needs_state_cache
def delete(code):
    return get_cache(STATE_COLLECT).delete(code)


def main():
    """
    Run this as a program to see the output formats!
    """
    # print("Interactive test of state data module.")
    # print('\n***************\n')
    # print(f'{fetch_list()=}')
    # print('\n***************\n')
    # print(f'{fetch_dict()=}')
    # print('\n***************\n')
    # print(f'{get_choices()=}')
    # print('\n***************\n')
    # print(f'{fetch_by_code("CT")=}')
    # print('\n***************\n')
    # print(f'{fetch_codes(div="NEWENG")=}')
    print('\n***************\n')
    print(f'{get_choices_by_fips()=}')


if __name__ == '__main__':
    main()
