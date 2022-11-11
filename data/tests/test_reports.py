"""
Test suite for stored reports.
"""

from copy import deepcopy

import pytest

import data.db_connect as dbc
import data.reports as rpts

TEST_QRY_PARAMS = 'api_ids=200'
GOOD_USER_ID = 'gcallah@mac.com'
TEST_RPT = {
    rpts.QRY_PARAMS: TEST_QRY_PARAMS,
    rpts.USER: GOOD_USER_ID,
    rpts.CREATE_DATE: '2022/10/10',
    rpts.EXPIRE_DATE: None,
}

# We can do this globally here because it's not running on the server.
db_nm = dbc.setup_connection(dbc.API_DB)


@pytest.fixture(scope='function')
def a_rpt():
    """
    Creates one rpt, then deletes it after test runs.
    We deepcopy TEST_RPT so a test adding to the dict
    does not blow up other tests.
    """
    test_rpt = deepcopy(TEST_RPT)
    dbc.insert_doc(db_nm, rpts.RPT_COLLECT, test_rpt)
    yield
    dbc.del_one(db_nm, rpts.RPT_COLLECT,
                filters={rpts.QRY_PARAMS: TEST_RPT[rpts.QRY_PARAMS]})


@pytest.fixture(scope='function')
def add_rpt():
    """
    Creates one rpt, then does NOT delete it after test runs,
    so we can test deletion!
    We deepcopy TEST_RPT so a test adding to the dict
    does not blow up other tests.
    """
    test_rpt = deepcopy(TEST_RPT)
    dbc.insert_doc(db_nm, rpts.RPT_COLLECT, test_rpt)


def test_create_rpt_bad_params():
    with pytest.raises(ValueError):
        rpts.create_rpt('api_ids:200', GOOD_USER_ID)


def test_create_rpt_bad_user():
    with pytest.raises(ValueError):
        rpts.create_rpt(TEST_QRY_PARAMS, 'An invalid user id!')


def test_create_rpt_bad_expire():
    with pytest.raises(ValueError):
        rpts.create_rpt(TEST_QRY_PARAMS, GOOD_USER_ID,
                        expire_date='An invalid date!')


def test_create_rpt():
    ret = rpts.create_rpt(TEST_QRY_PARAMS, GOOD_USER_ID, expire_date='2022/10/10')
    assert ret is not None
    dbc.del_one(db_nm, rpts.RPT_COLLECT,
                filters={rpts.QRY_PARAMS: TEST_RPT[rpts.QRY_PARAMS]})


def test_fetch_rpt(a_rpt):
    rec1 = dbc.fetch_one(db_nm, rpts.RPT_COLLECT)
    rec_id = rpts.get_rpt_id(rec1)
    rec2 = rpts.fetch_rpt(rec_id)
    assert rec1 == rec2


def test_del_rpt(add_rpt):
    rec1 = dbc.fetch_one(db_nm, rpts.RPT_COLLECT)
    rpt_id = rpts.get_rpt_id(rec1)
    rpts.del_rpt(rpt_id)
    assert dbc.fetch_by_id(db_nm, rpts.RPT_COLLECT, rpt_id) is None


def test_is_rpt_valid(a_rpt):
    rec1 = dbc.fetch_one(db_nm, rpts.RPT_COLLECT,
                         filters={rpts.QRY_PARAMS: TEST_RPT[rpts.QRY_PARAMS]})
    assert rpts.is_rpt_valid(rpts.get_rpt_id(rec1))
