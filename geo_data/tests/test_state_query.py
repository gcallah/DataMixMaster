"""
This module tests our code for managing API categories.
"""
import pytest

import geo_data.state_query as sqry


@pytest.fixture(scope='function')
def temp_state():
    """
    Creates a state, then deletes it after test runs.
    """
    sqry.add_state(sqry.TEST_STATE)
    yield
    sqry.del_state(sqry.TEST_STATE)


def test_fetch_states(temp_state):
    states = sqry.fetch_states()
    assert(isinstance(states, list))
    assert(len(states) > 0)


def test_fetch_states_as_dict(temp_state):
    states = sqry.fetch_states_as_dict()
    assert(isinstance(states, dict))
    assert(len(states) > 0)
