import pytest

import hmda.utils.aggr_util_flds as agf

from geo_data.consts import COUNTRIES
import geo_data.geo_entities as ge


def test_get_sub_lvl_code():
    ret = ge.get_sub_lvl_code(agf.CNTRY)
    assert isinstance(ret, str)
    assert ret == ge.REGION_CODE


def test_get_sub_lvl_code_fake_code():
    ret = ge.get_sub_lvl_code('anything')
    assert ret is None


def test_get_lvl_code():
    ret = ge.get_lvl_code(ge.REGION)
    assert isinstance(ret, str)
    assert ret == ge.REGION_CODE


def test_get_lvl_code_fake_code():
    ret = ge.get_lvl_code('anything')
    assert ret is None


def test_get_lvl_from_code():
    ret = ge.get_lvl_from_code(agf.CNTRY)
    assert isinstance(ret, str)
    assert ret == agf.CNTRY


def test_get_lvl_from_code_fake_code():
    ret = ge.get_lvl_from_code('anything')
    assert ret is None


def test_get_sub_lvl():
    ret = ge.get_sub_lvl(ge.UN_REGION)
    assert isinstance(ret, str)
    assert ret == ge.unsrflds.UN_SUBREGION


def test_get_sub_lvl_fake_code():
    ret = ge.get_sub_lvl('anything')
    assert ret is None


def test_get_collect_nm():
    ret = ge.get_collect_nm(ge.UN_REGION)
    assert isinstance(ret, str)
    assert ret == ge.unrq.UN_REGION_COLLECT


def test_get_collect_nm_fake_code():
    ret = ge.get_collect_nm('anything')
    assert ret is None


def test_get_url_val():
    ret = ge.get_url_val(ge.UNCOUNTRY)
    print(f'{ret=}')
    assert isinstance(ret, str)
    assert ret == COUNTRIES


def test_get_url_val_bad():
    ret = ge.get_url_val('anything')
    assert ret is None


def test_new():
    # write as new test here
    assert True
