import json

import pytest

import datasource.county as ct

GOOD_FLDS = ct.GOOD_FLDS
BAD_STATE_FLDS = {
    ct.COUNTY_NM: ct.TEST_NAME,
    ct.STATE: 'A bad state',
    ct.FIPS: ct.TEST_FIPS,
}


@pytest.fixture(scope='function')
def new_county():
    return ct.County(ct.TEST_FIPS, GOOD_FLDS)


def test_create_county(new_county):
    assert new_county.get_id() == ct.TEST_FIPS


def test_create_county_bad_state():
    with pytest.raises(ValueError):
        ct.County(ct.TEST_FIPS, BAD_STATE_FLDS)


def test_create_county_bad_fips():
    with pytest.raises(ValueError):
        ct.County('q345345qerwr', GOOD_FLDS)


def test_to_json(new_county):
    """
    `json.dumps()` will throw an exception on invalid json.
    """
    json_str = json.dumps(new_county.to_json())
    assert(isinstance(json_str, str))
