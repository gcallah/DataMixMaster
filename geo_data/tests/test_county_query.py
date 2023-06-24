import pytest

import geo_data.county_query as cqry


@pytest.fixture(scope='function')
def temp_county():
    ret = cqry.add_county(cqry.TEST_COUNTY)
    yield ret
    cqry.del_county(cqry.TEST_FIPS)


def test_fetch_county_by_fips(temp_county):
    county = cqry.fetch_county_by_fips(cqry.TEST_FIPS)
    assert county[cqry.FIPS] == cqry.TEST_FIPS


def test_fetch_counties(temp_county):
    counties = cqry.fetch_counties()
    assert isinstance(cqry.fetch_counties(), list)
    assert len(counties) > 0


def test_fetch_counties_one_state(temp_county):
    counties = cqry.fetch_counties(cqry.TEST_STATE)
    assert isinstance(counties, list)
    assert len(counties) > 0


def test_fetch_counties_as_dict(temp_county):
    counties = cqry.fetch_counties_as_dict()
    assert isinstance(counties, dict)
    assert len(counties) > 0


def test_fetch_counties_as_dict_one_state(temp_county):
    counties = cqry.fetch_counties_as_dict(cqry.TEST_STATE)
    assert isinstance(counties, dict)
    assert len(counties) > 0


def test_fetch_counties_y_state(temp_county):
    counties = cqry.fetch_counties_by_state(cqry.TEST_STATE)
    assert isinstance(counties, list)
    assert len(counties) > 0


def test_get_state_fips_list(temp_county):
    fips = cqry.get_state_fips_list(cqry.TEST_STATE)
    assert isinstance(fips, list)
    assert len(fips) > 0
