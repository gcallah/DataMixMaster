"""
This is our interface to our state data.
We never expect our users to add or delete state,
so we make no provisions for that.
"""
from copy import deepcopy

import backendcore.data.db_connect as dbc

import data.query as qry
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


state_list = None
state_dict = None
choices = None


def is_valid(code):
    states = fetch_dict()
    return code in states


def fetch_list():
    """
    Fetch all states: returns a list.
    """
    global state_list
    if not state_list:
        state_list = []
        db_nm = dbc.setup_connection(STATE_DB)
        state_list = dbc.fetch_all(db_nm, STATE_COLLECT, no_id=True,
                                   sort=dbc.ASC, sort_fld=STATE_NM)
    return deepcopy(state_list)


def fetch_dict():
    """
    Sometimes it is more convenient to have a dictionary
    than a list!
    """
    global state_dict
    if not state_dict:
        state_dict = qry.list_to_dict(STATE_CODE, fetch_list())
    return deepcopy(state_dict)


def fetch_by_div(div: str) -> dict:
    return qry.fetch_by_fld_val(DIVISION, div, fetch_dict())


def fetch_state_codes(div=None):
    # exists to not break existing code
    return fetch_codes(div=div)


def fetch_codes(div=None):
    """
    Fetch all 2 letter states codes: returns a list.
    """
    if div is not None:
        state_dict = fetch_by_div(div=div)
    else:
        state_dict = fetch_dict()
    return list(state_dict.keys())


def get_fips():
    fips = []
    states = fetch_list()
    for state in states:
        fips.append(state[FIPS])
    return fips


def get_choices() -> dict:
    global choices
    if not choices:
        choices = qry.get_choices(fetch_list(), STATE_CODE, STATE_NM)
    return deepcopy(choices)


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


def clear_cache():
    global state_list
    global state_dict
    global choices
    state_list = None
    state_dict = None
    choices = None


def add(state):
    db_nm = dbc.setup_connection(STATE_DB)
    ret = dbc.insert_doc(db_nm, STATE_COLLECT, state)
    clear_cache()
    return ret


def delete(code):
    db_nm = dbc.setup_connection(STATE_DB)
    ret = dbc.del_one(db_nm, STATE_COLLECT, {STATE_CODE: code})
    clear_cache()
    return ret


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
