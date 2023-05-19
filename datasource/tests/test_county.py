import json

import pytest

import datasource.county as ct

TEST_STATE = 'CT'
TEST_NAME = 'Fairfield'
TEST_FIPS = '01001'  # not the right fips but so what?


@pytest.fixture(scope='function')
def new_county():
    return ct.County(TEST_FIPS, TEST_NAME, TEST_STATE)


def test_create_county(new_county):
    assert new_county.get_id() == TEST_FIPS


def test_create_county_bad_state():
    with pytest.raises(ValueError):
        ct.County(TEST_FIPS, TEST_NAME, 'A bad state abbrev.')


def test_create_county_bad_fips():
    with pytest.raises(ValueError):
        ct.County('q345345qerwr', TEST_NAME, TEST_STATE)


def test_to_json(new_county):
    """
    `json.dumps()` will throw an exception on invalid json.
    """
    json_str = json.dumps(new_county.to_json())
    assert(isinstance(json_str, str))
