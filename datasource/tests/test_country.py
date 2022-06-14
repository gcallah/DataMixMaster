import json

import datasource.country as cnt

TEST_CODE = 'iuahw'

def test_create_cat():
    new_cntry = cnt.Country(TEST_CODE, 'Test name')
    assert new_cntry.get_id() == TEST_CODE


def test_to_json():
    """
    `json.dumps()` will throw an exception on invalid json.
    """
    new_cntry = cnt.Country(TEST_CODE, 'Test name')
    json_str = json.dumps(new_cntry.to_json())
    assert(isinstance(json_str, str))
