from copy import deepcopy

import pytest

import geo_data.region_query as rqry


@pytest.fixture(scope='function')
def temp_reg():
    reg_dict = deepcopy(rqry.TEST_REGION)
    ret = rqry.add(reg_dict)
    yield ret
    rqry.delete(rqry.TEST_REGION_CODE)


def test_fetch_codes(temp_reg):
    codes = rqry.fetch_codes()
    assert isinstance(codes, list)
    assert rqry.TEST_REGION_CODE in codes


def test_fetch_regions(temp_reg):
    regs = rqry.fetch_regions()
    assert isinstance(regs, list)
    assert len(regs) > 0


def test_fetch_dict(temp_reg):
    regs = rqry.fetch_dict()
    assert isinstance(regs, dict)
    assert len(regs) > 0


def test_get_choices(temp_reg):
    choices = rqry.get_choices()
    assert rqry.TEST_REGION_CODE in choices
