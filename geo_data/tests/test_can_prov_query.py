from copy import deepcopy

import pytest

import geo_data.can_prov_query as cpqry


@pytest.fixture(scope='function')
def temp_reg():
    reg_dict = deepcopy(cpqry.TEST_CAN_PROV)
    ret = cpqry.add(reg_dict)
    yield ret
    cpqry.delete(cpqry.TEST_CAN_PROV_CODE)


def test_fetch_list(temp_reg):
    regs = cpqry.fetch_list()
    assert isinstance(regs, list)
    assert len(regs) > 0


def test_fetch_dict(temp_reg):
    regs = cpqry.fetch_dict()
    assert isinstance(regs, dict)
    assert len(regs) > 0


def test_get_choices(temp_reg):
    choices = cpqry.get_choices()
    assert cpqry.TEST_CAN_PROV_CODE in choices
