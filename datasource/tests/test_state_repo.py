
"""
Tests for our state repo.
"""
import pytest

import data.states as db_st
import datasource.state as st
import datasource.state_repo as srepo

TEST_STATE_REPO = srepo.States()
TEST_CODE = 'TST'
TEST_STATE = st.State(TEST_CODE, 'Some God-forsaken state')


def test_good_state_insert():
    TEST_STATE_REPO.insert(TEST_STATE)
    assert TEST_STATE.get_id() in TEST_STATE_REPO
    TEST_STATE_REPO.clear()


def test_bad_state_insert():
    with pytest.raises(TypeError):
        # anything inserted besides a Country should fail!
        TEST_STATE_REPO.insert(7)


def test_states_fetch_dict():
    assert isinstance(srepo.fetch_states(), dict)
