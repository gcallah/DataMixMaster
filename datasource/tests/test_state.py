import json

import pytest

import datasource.state as st


@pytest.fixture(scope='function')
def new_state():
    return st.State(st.TEST_CODE, st.TEST_STATE_FLDS)


def test_create_state(new_state):
    assert new_state.get_id() == st.TEST_CODE


def test_to_json(new_state):
    """
    `json.dumps()` will throw an exception on invalid json.
    """
    json_str = json.dumps(new_state.to_json())
    assert(isinstance(json_str, str))
