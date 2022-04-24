import json

import datasource.category as cat

TEST_CODE = 'iuahw'

def test_create_cat():
    new_cat = cat.Category(TEST_CODE, 'Test name')
    assert new_cat.get_id() == TEST_CODE


def test_to_json():
    """
    `json.dumps()` will throw an exception on invalid json.
    """
    new_cat = cat.Category(TEST_CODE, 'Test name')
    json_str = json.dumps(new_cat.to_json())
    assert(isinstance(json_str, str))
