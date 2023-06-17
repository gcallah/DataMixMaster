
"""
Tests for our county repo.
"""
from unittest.mock import patch

import pytest

import datasource.county as ct
import datasource.data_repos.us_county_repo as crepo

crepo.load_repos()
TEST_COUNTY = ct.County(ct.TEST_FIPS, ct.GOOD_FLDS)
TEST_STATE2 = 'DC'


@pytest.fixture(scope='function')
def temp_county():
    ret = crepo.counties.insert(TEST_COUNTY)
    yield ret
    crepo.counties.remove(ct.TEST_FIPS)


def test_fetch_county(temp_county):
    assert crepo.fetch_county(ct.TEST_FIPS) is not None


def test_get_county_nm(temp_county):
    assert crepo.get_county_nm(ct.TEST_FIPS) == ct.TEST_NAME


def test_get_county_nm_not_there():
    assert crepo.get_county_nm('88888') is None


def test_good_county_insert():
    crepo.counties.insert(TEST_COUNTY)
    assert TEST_COUNTY.get_id() in crepo.counties
    crepo.counties.remove(ct.TEST_FIPS)


def test_bad_county_insert():
    with pytest.raises(TypeError):
        # anything inserted besides a County should fail!
        crepo.counties.insert(7)


def test_counties_fetch_dict(temp_county):
    assert isinstance(crepo.fetch_counties(), dict)


TEST_COUNTIES_BY_STATE = {
    ct.TEST_STATE: {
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


@pytest.mark.skip('Must rethink in light of new repo structure.')
def test_get_county_choices(mock_fetch_counties_by_state):
    counties_by_state = crepo.get_county_choices()
    assert isinstance(counties_by_state, dict)
    print(f'{counties_by_state=}')
    assert ct.TEST_STATE in counties_by_state
    assert TEST_STATE2 in counties_by_state
