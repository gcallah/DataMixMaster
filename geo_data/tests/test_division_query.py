import pytest

import geo_data.division_query as dqry


@pytest.fixture(scope='function')
def temp_div():
    ret = dqry.add_div(dqry.TEST_DIV)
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


@pytest.mark.skip('Not ready for region query yet.')
def test_fetch_divisions_by_region(temp_div):
    divs = dqry.fetch_divisions_as_dict(dqry.TEST_STATE)
    assert isinstance(divs, dict)
    assert len(divs) > 0
