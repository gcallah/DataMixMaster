import json

import datasource.state as st

TEST_ABBREV = 'iu'

def test_create_state():
    new_state = st.State(TEST_ABBREV, 'Test name')
    assert new_state.get_id() == TEST_ABBREV


def test_to_json():
    """
    `json.dumps()` will throw an exception on invalid json.
    """
    new_state = st.State(TEST_ABBREV, 'Test name')
    json_str = json.dumps(new_state.to_json())
    assert(isinstance(json_str, str))
