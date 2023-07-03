from copy import deepcopy

import pytest

import geo_data.division_query as dqry


@pytest.fixture(scope='function')
def temp_div():
    div_dict = deepcopy(dqry.TEST_DIV)
    ret = dqry.add_div(div_dict)
    yield ret
    dqry.del_div(dqry.TEST_DIV_CODE)


def test_fetch_divisions(temp_div):
    divs = dqry.fetch_divisions()
    assert isinstance(divs, list)
    assert len(divs) > 0


def test_fetch_divisions_as_dict(temp_div):
    divs = dqry.fetch_divisions_as_dict()
    assert isinstance(divs, dict)
    assert len(divs) > 0


def test_fetch_divisions_as_dict_w_region(temp_div):
    divs = dqry.fetch_divisions_as_dict(region=dqry.TEST_REGION)
    assert isinstance(divs, dict)
    assert len(divs) > 0
    for div in divs:
        assert divs[div][dqry.REGION] == dqry.TEST_REGION



def test_fetch_divisions_as_dict_w_bad_region(temp_div):
    divs = dqry.fetch_divisions_as_dict(region='Not a region')
    assert isinstance(divs, dict)
    assert len(divs) == 0


def test_fetch_division_by_code(temp_div):
    print(f'{dqry.TEST_DIV=}')
    assert dqry.fetch_division_by_code(dqry.TEST_DIV_CODE) == dqry.TEST_DIV
