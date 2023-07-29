from copy import deepcopy

import pytest

import geo_data.un_countries_query as uncntrqry


@pytest.fixture(scope='function')
def temp_countries():
    countries_dict = deepcopy(uncntrqry.TEST_COUNTRY)
    ret = uncntrqry.add(countries_dict)
    yield ret
    uncntrqry.delete(uncntrqry.TEST_COUNTRY_CODE)


def test_fetch_list(temp_countries):
    countries = uncntrqry.fetch_list()
    assert isinstance(countries, list)
    assert len(countries) > 0


def test_fetch_dict(temp_countries):
    countries = uncntrqry.fetch_dict()
    assert isinstance(countries, dict)
    assert len(countries) > 0

