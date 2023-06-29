"""
This is our interface to our state data.
We never expect our users to add or delete state,
so we make no provisions for that.
"""
import data.db_connect as dbc

from geo_data.consts import (
    FIPS,
)
from geo_data.state_fields import (
    DIVISION,
    STATE_CODE,
    STATE_NM,
)

SUCCESS = 0
STATE_DOESNT_EXIST = -2

STATE_DB = dbc.GEO_DB
STATE_COLLECT = 'states'

TEST_DIV = 'OLIVIA'

TEST_STATE = {
    STATE_CODE: 'XY',
    STATE_NM: 'Xanadu',
    FIPS: '99',
    DIVISION: TEST_DIV,
}


def fetch_states():
    """
    Fetch all states: returns a list.
    """
    db_nm = dbc.setup_connection(STATE_DB)

    raw_state_list = dbc.fetch_all(db_nm, STATE_COLLECT, no_id=True,
                                   sort=dbc.ASC, sort_fld=STATE_NM)
    filt_state_list = []
    for state in raw_state_list:
        filt_state_list.append(state)
    return filt_state_list


def fetch_state_codes():
    """
    Fetch all 2 letter states codes: returns a list.
    """
    db_nm = dbc.setup_connection(STATE_DB)
    proj = {STATE_CODE: 1}

    raw_state_list = dbc.select(db_nm, STATE_COLLECT, proj=proj, no_id=True)
    filt_state_list = []
    for state in raw_state_list:
        filt_state_list.append(state[STATE_CODE])
    return filt_state_list


def fetch_states_as_dict(div=None):
    """
    Sometimes it is more convenient to have a dictionary
    than a list!
    """
    state_list = fetch_states()
    state_dict = {}
    for state in state_list:
        if div and div != state[DIVISION]:
            continue
        state_dict[state[STATE_CODE]] = state
    return state_dict


def fetch_state_by_code():
    pass


"""
Right now add and del state are only used by tests, and
so don't need tests themselves.
"""


def add_state(state):
    db_nm = dbc.setup_connection(STATE_DB)
    return dbc.insert_doc(db_nm, STATE_COLLECT, state)


def del_state(state):
    db_nm = dbc.setup_connection(STATE_DB)
    return dbc.del_one(db_nm, STATE_COLLECT, state)


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of state data module.")
    print(f'{fetch_states()=}')
    print(f'{fetch_states_as_dict()=}')


if __name__ == '__main__':
    main()
