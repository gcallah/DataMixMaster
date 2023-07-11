from copy import deepcopy

import pytest

import geo_data.census_tract_query as ctqry


@pytest.fixture(scope='function')
def temp_ct():
    div_dict = deepcopy(ctqry.TEST_CTRACT)
    ret = ctqry.add(div_dict)
    yield ret
    ctqry.delete(ctqry.TEST_CTRACT_CODE)


def test_fetch_list(temp_ct):
    divs = ctqry.fetch_list()
    assert isinstance(divs, list)
    assert len(divs) > 0


def test_fetch_dict(temp_ct):
    divs = ctqry.fetch_dict()
    assert isinstance(divs, dict)
    assert len(divs) > 0


def test_fetch_by_code(temp_ct):
    pass
    div = ctqry.fetch_by_code(ctqry.TEST_CTRACT_CODE)
    for fld in div:
        assert div[fld] == ctqry.TEST_CTRACT[fld]
