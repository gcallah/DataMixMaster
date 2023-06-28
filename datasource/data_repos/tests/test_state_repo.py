
"""
Tests for our state repo.
"""
import pytest

import datasource.state as st
import datasource.data_repos.state_repo as srepo

srepo.load_repos()

TEST_CODE = 'TST'
TEST_STATE = st.State(TEST_CODE, 'Some God-forsaken state')


@pytest.fixture(scope='function')
def temp_state():
    srepo.states.insert(TEST_STATE)
    yield
    srepo.states.clear()


def test_good_state_insert(temp_state):
    assert TEST_STATE.get_id() in srepo.states


def test_bad_state_insert():
    with pytest.raises(TypeError):
        # anything inserted besides a State should fail!
        srepo.states.insert(7)


def test_states_fetch_dict():
    assert isinstance(srepo.fetch_states(), dict)


def test_fetch_state_by_code(temp_state):
    state = srepo.fetch_state_by_code(TEST_CODE)
    assert state is not None
    assert isinstance(state, dict)
    assert len(state) > 0


def test_fetch_state_by_missing_code(temp_state):
    assert srepo.fetch_state_by_code('Not a state code!') is None
