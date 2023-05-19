import json

import datasource.country as cnt

TEST_CODE3 = 'iua'
TEST_CODE2 = 'iu'


def test_create_country():
    new_cntry = cnt.Country(TEST_CODE3, 'Test name', TEST_CODE2)
    assert new_cntry.get_id() == TEST_CODE3


def test_to_json():
    """
    `json.dumps()` will throw an exception on invalid json.
    """
    new_cntry = cnt.Country(TEST_CODE3, 'Test name', TEST_CODE2)
    json_str = json.dumps(new_cntry.to_json())
    assert(isinstance(json_str, str))
