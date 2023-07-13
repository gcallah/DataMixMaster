"""
This is our interface to our state data.
We never expect our users to add or delete state,
so we make no provisions for that.
"""
from copy import deepcopy

import data.db_connect as dbc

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

TEST_STATE = {
    STATE_CODE: TEST_STATE_CODE,
    STATE_NM: TEST_STATE_NM,
    FIPS: '99',
    DIVISION: TEST_DIV,
    COUNTY_LINK: '[Some link](https://somewhere.com)'
}


state_list = None
state_dict = None
choices = None


def fetch_list():
    """
    Fetch all states: returns a list.
    """
    global state_list
    if not state_list:
        state_list = []
        db_nm = dbc.setup_connection(STATE_DB)
        raw_state_list = dbc.fetch_all(db_nm, STATE_COLLECT, no_id=True,
                                       sort=dbc.ASC, sort_fld=STATE_NM)
        for state in raw_state_list:
            state_list.append(state)
    return deepcopy(state_list)


def fetch_dict(div=None):
    """
    Sometimes it is more convenient to have a dictionary
    than a list!
    """
    global state_dict
    if not state_dict:
        state_dict = {}
        state_list = fetch_list()
        for state in state_list:
            state_dict[state[STATE_CODE]] = state
    this_dict = deepcopy(state_dict)
    if div:
        del_list = []
        for code in this_dict:
            if div != this_dict[code][DIVISION]:
                del_list.append(code)
        for code in del_list:
            del this_dict[code]
    return this_dict


def fetch_state_codes(div=None):
    # exists to not break existing code
    return fetch_codes(div=div)


def fetch_codes(div=None):
    """
    Fetch all 2 letter states codes: returns a list.
    """
    state_dict = fetch_dict(div=div)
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
        choices = {}
        states = fetch_list()
        for state in states:
            choices[state[STATE_CODE]] = state[STATE_NM]
    return deepcopy(choices)


def get_state_nm(code):
    states = get_choices()
    return states.get(code, None)


def state_exists(code):
    states = fetch_dict()
    return code in states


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


def add(state):
    db_nm = dbc.setup_connection(STATE_DB)
    return dbc.insert_doc(db_nm, STATE_COLLECT, state)


def delete(code):
    db_nm = dbc.setup_connection(STATE_DB)
    return dbc.del_one(db_nm, STATE_COLLECT, {STATE_CODE: code})


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of state data module.")
    print('\n***************\n')
    print(f'{fetch_list()=}')
    print('\n***************\n')
    print(f'{fetch_dict()=}')
    print('\n***************\n')
    print(f'{fetch_dict(div="NEWENG")=}')
    print('\n***************\n')
    print(f'{get_choices()=}')
    print('\n***************\n')
    print(f'{fetch_by_code("CT")=}')
    print('\n***************\n')
    print(f'{fetch_codes(div="NEWENG")=}')
    print('\n***************\n')
    print(f'{get_fips()=}')


if __name__ == '__main__':
    main()
