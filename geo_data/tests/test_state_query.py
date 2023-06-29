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


def test_fetch_states_as_dict_w_div(temp_state):
    """
    We test with a fake division we inserted, so there ought
    to be only one.
    """
    states = sqry.fetch_states_as_dict(div=sqry.TEST_DIV)
    assert isinstance(states, dict)
    assert len(states) == 1


def test_fetch_states_as_dict_w_bad_div(temp_state):
    states = sqry.fetch_states_as_dict(div='Not a div')
    assert len(states) == 0
