import pytest

import geo_data.county_query as cqry


@pytest.fixture(scope='function')
def temp_county():
    ret = cqry.add(cqry.TEST_COUNTY)
    yield ret
    cqry.delete(cqry.TEST_FIPS)


def test_get_county_nm(temp_county):
    name = cqry.get_county_nm(cqry.TEST_FIPS)
    assert name == cqry.TEST_COUNTY_NM


def test_fetch_by_fips(temp_county):
    county = cqry.fetch_by_fips(cqry.TEST_FIPS)
    assert county[cqry.FIPS] == cqry.TEST_FIPS


def test_fetch_list(temp_county):
    counties = cqry.fetch_list()
    assert isinstance(counties, list)
    assert len(counties) > 0


def test_fetch_list_one_state(temp_county):
    counties = cqry.fetch_list(cqry.TEST_STATE)
    assert isinstance(counties, list)
    assert len(counties) > 0


def test_fetch_dict(temp_county):
    counties = cqry.fetch_dict()
    assert isinstance(counties, dict)
    assert len(counties) > 0


def test_fetch_dict_one_state(temp_county):
    counties = cqry.fetch_dict(cqry.TEST_STATE)
    assert isinstance(counties, dict)
    assert len(counties) > 0


def test_fetch_by_state(temp_county):
    counties = cqry.fetch_by_state(cqry.TEST_STATE)
    assert isinstance(counties, list)
    assert len(counties) > 0


def test_get_state_fips_list(temp_county):
    fips = cqry.get_state_fips_list(cqry.TEST_STATE)
    assert isinstance(fips, list)
    assert len(fips) > 0
