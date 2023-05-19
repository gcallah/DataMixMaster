import json

import pytest

import datasource.county as ct

TEST_STATE = 'CT'
TEST_NAME = 'Fairfield'
TEST_FIPS = '01001'  # not the right fips but so what?


def test_create_county():
    new_county = ct.County(TEST_NAME, TEST_STATE, TEST_FIPS)
    assert new_county.get_id() == TEST_FIPS


def test_create_county_bad_state():
    with pytest.raises(ValueError):
        ct.County(TEST_NAME, 'A bad state abbrev.', TEST_FIPS)


def test_create_county_bad_fips():
    with pytest.raises(ValueError):
        ct.County(TEST_NAME, TEST_STATE, '2783472893748')


def test_to_json():
    """
    `json.dumps()` will throw an exception on invalid json.
    """
    new_county = ct.County(TEST_NAME, TEST_STATE, TEST_FIPS)
    json_str = json.dumps(new_county.to_json())
    assert(isinstance(json_str, str))
