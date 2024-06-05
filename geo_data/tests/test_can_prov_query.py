from copy import deepcopy

import pytest

import geo_data.can_prov_query as cpqry


@pytest.fixture(scope='function')
def temp_cp():
    try:
        cpqry.delete(cpqry.TEST_CAN_PROV_CODE)
    except ValueError:
        pass
    reg_dict = deepcopy(cpqry.TEST_CAN_PROV)
    ret = cpqry.add(reg_dict)
    yield ret
    cpqry.delete(cpqry.TEST_CAN_PROV_CODE)


def test_fetch_list(temp_cp):
    regs = cpqry.fetch_list()
    assert isinstance(regs, list)
    assert len(regs) > 0


def test_fetch_dict(temp_cp):
    regs = cpqry.fetch_dict()
    assert isinstance(regs, dict)
    assert len(regs) > 0


def test_get_choices(temp_cp):
    choices = cpqry.get_choices()
    assert cpqry.TEST_CAN_PROV_CODE in choices


def test_get_wiki_ids(temp_cp):
    wids = cpqry.get_wiki_ids()
    assert isinstance(wids, list)
    assert cpqry.TEST_WID in wids
