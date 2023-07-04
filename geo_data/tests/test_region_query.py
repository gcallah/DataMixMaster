from copy import deepcopy

import pytest

import geo_data.region_query as rqry


@pytest.fixture(scope='function')
def temp_reg():
    reg_dict = deepcopy(rqry.TEST_REGION)
    ret = rqry.add_reg(reg_dict)
    yield ret
    rqry.del_reg(rqry.TEST_REGION_CODE)


def test_fetch_regions(temp_reg):
    regs = rqry.fetch_regions()
    assert isinstance(regs, list)
    assert len(regs) > 0


def test_fetch_dict(temp_reg):
    regs = rqry.fetch_dict()
    assert isinstance(regs, dict)
    assert len(regs) > 0


# def test_fetch_region_by_code(temp_reg):
#     assert rqry.fetch_by_code(rqry.TEST_REGION_CODE) == rqry.TEST_REGION
