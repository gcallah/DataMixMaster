
"""
Our state data repo.
The data is stored wrongly: only suitable for fetching choices.
"""

import geo_data.state_query as sqry
import datasource.state as st
import datasource.data_repos.data_repo as repo

DICT = repo.DICT
LIST = repo.LIST


states = None


class States(repo.Repo):
    def __init__(self):
        """
        Loads all states automatically.
        """
        super().__init__()
        self.choices = {}
        self.load_all()

    def _new_state(self, doc_id, doc):
        return st.State(doc_id, doc)

    def insert(self, state):
        if not isinstance(state, st.State):
            raise TypeError('Invalid type for state repo: '
                            + f'{type(state)=}')
        else:
            super().insert(state.get_id(), state)

    def load_all(self):
        print(f'{repo.LOAD_MSG} states')
        states = sqry.fetch_states_as_dict()
        for code in states:
            self.insert(self._new_state(code, states[code]))
            self.choices[code] = states[code][sqry.STATE_NM]

    def get_choices(self):
        return self.choices


def load_repos():
    """
    Load all repos for this module.
    """
    global states
    if not states:
        states = States()


def clear_repos():
    global states
    states = None


def load_if_needed():
    if not states:
        load_repos()


def repos_are_loaded():
    if not states:
        return False
    else:
        return states.is_loaded()


def get_choices():
    load_if_needed()
    return states.get_choices()


def state_exists(state_abbrev):
    load_if_needed()
    return state_abbrev in states


def fetch_by_code(state_code: str) -> dict:
    load_if_needed()
    state = states.get_doc(state_code)
    if state:
        state = state.to_json()
    return state


def fetch_states(choices=True, fmt=DICT):
    """
    We should, as we can, replace calls to this func
    with choices == True to calls to get_choices, for clarity.
    """
    load_if_needed()
    if choices:
        return get_choices()
    elif fmt == DICT:
        return states.fetch_dict()
    else:
        return states.fetch_list()


def fetch_states_as_dict():
    states = fetch_states(choices=False)
    return states


def get_state_nm(state: str):
    states = fetch_states()
    return states.get(state, None)


def main():
    print("Interactive test of state repo load.")
    print(f'{fetch_states(choices=False)=}\n\n')
    print(f'{fetch_states(choices=True)=}\n\n')
    print(f'{get_state_nm("CT")=}')


if __name__ == '__main__':
    main()
