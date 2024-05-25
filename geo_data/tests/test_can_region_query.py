from copy import deepcopy

import pytest

import geo_data.can_region_query as crqry


@pytest.fixture(scope='function')
def temp_reg():
    reg_dict = deepcopy(crqry.TEST_REGION)
    ret = crqry.add(reg_dict)
    yield ret
    crqry.delete(crqry.TEST_REGION_CODE)


def test_fetch_codes(temp_reg):
    codes = crqry.fetch_codes()
    assert isinstance(codes, list)
    assert crqry.TEST_REGION_CODE in codes


def test_fetch_list(temp_reg):
    regs = crqry.fetch_list()
    assert isinstance(regs, list)
    assert len(regs) > 0


def test_fetch_dict(temp_reg):
    regs = crqry.fetch_dict()
    assert isinstance(regs, dict)
    assert len(regs) > 0


def test_get_choices(temp_reg):
    choices = crqry.get_choices()
    assert crqry.TEST_REGION_CODE in choices
