"""
This is our interface to our state data.
We never expect our users to add or delete state,
so we make no provisions for that.
"""
import data.db_connect as dbc

SUCCESS = 0
STATE_DOESNT_EXIST = -2

STATE_COLLECT = 'states'
STATE_ABBREV = 'abbrevation'
STATE_NM = 'name'

A_KNOWN_STATE_ABBREV = 'AL'  # for testing


# In the future, maybe we handle this differently.
db_nm = dbc.setup_connection(dbc.API_DB)


def state_as_dict(state):
    """
    This function feels a little fishy to me:
    couldn't we do this more easily since it is a dict?
    """
    return {STATE_ABBREV: state[STATE_ABBREV],
            STATE_NM: state[STATE_NM]}


def fetch_states():
    """
    Fetch all states: returns a list.
    """
    raw_state_list = dbc.fetch_all(db_nm, STATE_COLLECT,
                                   sort=dbc.ASC, sort_fld=STATE_NM)
    filt_state_list = []
    for state in raw_state_list:
        filt_state_list.append(state_as_dict(state))
    return filt_state_list


def fetch_states_as_dict():
    """
    Sometimes it is more convenient to have a dictionary
    than a list!
    """
    state_list = fetch_states()
    state_dict = {}
    for state in state_list:
        state_dict[state[STATE_ABBREV]] = state[STATE_NM]
    return state_dict


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of state data module.")
    print(f'{fetch_states()=}')
    print(f'{fetch_states_as_dict()=}')


if __name__ == '__main__':
    main()
