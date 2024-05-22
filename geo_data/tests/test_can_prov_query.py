from copy import deepcopy

import pytest

import geo_data.can_prov_query as cpqry


@pytest.fixture(scope='function')
def temp_reg():
    reg_dict = deepcopy(cpqry.TEST_CAN_PROV)
    ret = cpqry.add(reg_dict)
    yield ret
    cpqry.delete(cpqry.TEST_CAN_PROV_CODE)


def test_fetch_codes(temp_reg):
    codes = cpqry.fetch_codes()
    assert isinstance(codes, list)
    assert cpqry.TEST_CAN_PROV_CODE in codes


def test_fetch_can_provs(temp_reg):
    regs = cpqry.fetch_can_provs()
    assert isinstance(regs, list)
    assert len(regs) > 0


def test_fetch_dict(temp_reg):
    regs = cpqry.fetch_dict()
    assert isinstance(regs, dict)
    assert len(regs) > 0


def test_get_choices(temp_reg):
    choices = cpqry.get_choices()
    assert cpqry.TEST_CAN_PROV_CODE in choices
