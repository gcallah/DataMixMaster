"""
This module tests our code for managing API categories.
"""
import pytest

import data.countries as cntries


@pytest.fixture(scope='function')
def temp_country():
    """
    Category fixture. Creates a category, then deletes it after test runs.
    """
    cntries.add_country(cntries.TEST_COUNTRY)
    yield
    cntries.del_country(cntries.TEST_COUNTRY)


def test_fetch_cntries(temp_country):
    countries = cntries.fetch_countries()
    assert(isinstance(countries, list))
    assert(len(countries) > 0)


def test_fetch_cntries_as_dict(temp_country):
    countries = cntries.fetch_countries_as_dict()
    assert(isinstance(countries, dict))
    assert(len(countries) > 0)
