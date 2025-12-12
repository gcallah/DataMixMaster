"""
This module tests our code for managing API categories.
"""
import pytest

import geo_data.country_query as cqry


def is_valid_country_dict(countries):
    assert isinstance(countries, dict)
    assert (len(countries) > 0)
    for country in countries:
        assert isinstance(countries[country], dict)


@pytest.fixture(scope='function')
def temp_country():
    """
    Creates a country, then deletes it after test runs.
    """
    cqry.add(cqry.TEST_COUNTRY)
    yield
    cqry.delete(cqry.TEST_CNTRY_CODE)


def test_exists(temp_country):
    assert cqry.exists(cqry.TEST_CNTRY_CODE)


def test_not_exists(temp_country):
    assert not cqry.exists('Not a country code!')


def test_fetch_list(temp_country):
    countries = cqry.fetch_list()
    assert isinstance(countries, list)
    assert (len(countries) > 0)
    for country in countries:
        assert isinstance(country, dict)


def test_fetch_dict(temp_country):
    countries = cqry.fetch_dict()
    is_valid_country_dict(countries)


def test_get_choices(temp_country):
    choices = cqry.get_choices()
    assert isinstance(choices, dict)
    assert (len(choices) > 0)
    for choice in choices:
        assert isinstance(choices[choice], str)


def test_fetch_by_subregion(temp_country):
    countries = cqry.fetch_by_subregion(cqry.TEST_SUBREGION)
    is_valid_country_dict(countries)


def test_fetch_by_subregion_not_there(temp_country):
    countries = cqry.fetch_by_subregion('Not a subregion!')
    assert len(countries) == 0
