import pytest

import hmda.utils.aggr_util_flds as agf

import geo_data.geo_entities as ge


def test_get_sub_lvl_code():
    ret = ge.get_sub_lvl_code(agf.CNTRY)
    assert isinstance(ret, str)
    assert ret == ge.REGION_CODE

def test_get_sub_lvl_code_fake_code():
    ret = ge.get_sub_lvl_code('anything')
    assert ret is None
