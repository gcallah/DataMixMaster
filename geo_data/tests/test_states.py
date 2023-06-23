"""
This module tests our code for managing API categories.
"""
import pytest

import geo_data.states as sts


@pytest.fixture(scope='function')
def temp_state():
    """
    Creates a state, then deletes it after test runs.
    """
    sts.add_state(sts.TEST_STATE)
    yield
    sts.del_state(sts.TEST_STATE)


def test_fetch_sts(temp_state):
    states = sts.fetch_states()
    assert(isinstance(states, list))
    assert(len(states) > 0)


def test_fetch_sts_as_dict(temp_state):
    states = sts.fetch_states_as_dict()
    assert(isinstance(states, dict))
    assert(len(states) > 0)
