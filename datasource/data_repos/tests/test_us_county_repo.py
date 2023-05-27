
"""
Tests for our county repo.
"""
from unittest.mock import patch

import pytest

import datasource.county as ct
import datasource.data_repos.us_county_repo as crepo

crepo.load_repos()
TEST_CODE = '9' * ct.FIPS_LEN
TEST_STATE = 'CT'
TEST_NAME = 'Some God-forsaken county'
TEST_COUNTY = ct.County(TEST_CODE, TEST_NAME, TEST_STATE)
TEST_STATE2 = 'DC'


@pytest.fixture(scope='function')
def temp_county():
    ret = crepo.counties.insert(TEST_COUNTY)
    yield ret
    crepo.counties.remove(TEST_CODE)


def test_fetch_county(temp_county):
    assert crepo.fetch_county(TEST_CODE) is not None


def test_get_county_nm(temp_county):
    assert crepo.get_county_nm(TEST_CODE) == TEST_NAME


def test_get_county_nm_not_there():
    assert crepo.get_county_nm('88888') is None


def test_good_county_insert():
    crepo.counties.insert(TEST_COUNTY)
    assert TEST_COUNTY.get_id() in crepo.counties
    crepo.counties.remove(TEST_CODE)


def test_bad_county_insert():
    with pytest.raises(TypeError):
        # anything inserted besides a County should fail!
        crepo.counties.insert(7)


def test_counties_fetch_dict(temp_county):
    assert isinstance(crepo.fetch_counties(), dict)


TEST_COUNTIES_BY_STATE = {
    TEST_STATE: {
        '09001': 'Fairfield County',
        '09003': 'Hartford County',
        '09005': 'Litchfield County',
        '09007': 'Middlesex County',
        '09009': 'New Haven County',
        '09011': 'New London County',
        '09013': 'Tolland County',
        '09015': 'Windham County'
    },
    TEST_STATE2: {
        '11001': 'District of Columbia'
    },
}


@patch('geo_data.county_query.fetch_counties_by_state',
       return_value=TEST_COUNTIES_BY_STATE)
def test_fetch_counties_by_state(mock_fetch_counties_by_state):
    counties_by_state = crepo.fetch_counties_by_state()
    assert isinstance(counties_by_state, dict)
    print(f'{counties_by_state=}')
    assert TEST_STATE in counties_by_state
    assert TEST_STATE2 in counties_by_state
