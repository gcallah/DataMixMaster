"""
This module tests our code for managing API categories.
"""
import pytest

import geo_data.country_query as cqry


@pytest.fixture(scope='function')
def temp_country():
    """
    Creates a country, then deletes it after test runs.
    """
    cqry.add(cqry.TEST_COUNTRY)
    yield
    cqry.delete(cqry.TEST_CNTRY_CODE)


def test_country_exists(temp_country):
    assert cqry.country_exists(cqry.TEST_CNTRY_CODE)


def test_country_not_exists(temp_country):
    assert not cqry.country_exists('Not a country code!')


def test_fetch_list(temp_country):
    countries = cqry.fetch_list()
    assert(isinstance(countries, list))
    assert(len(countries) > 0)
    for country in countries:
        assert isinstance(country, dict)


def test_fetch_dict(temp_country):
    countries = cqry.fetch_dict()
    assert(isinstance(countries, dict))
    assert(len(countries) > 0)
    for country in countries:
        assert isinstance(countries[country], dict)


def test_get_choices(temp_country):
    choices = cqry.get_choices()
    assert(isinstance(choices, dict))
    assert(len(choices) > 0)
    for choice in choices:
        assert isinstance(choices[choice], str)
