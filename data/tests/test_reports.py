import pytest

import data.db_connect as dbc
import data.reports as rpts

TEST_DB = dbc.API_DB

TEST_RPT = {
    rpts.QRY_STR: 'report/create?api_ids=200',
    rpts.USER: 'gcallah@mac.com',
    rpts.CREATE_DATE: '2022/10/10',
    rpts.EXPIRE_DATE: None,
}


@pytest.fixture(scope='function')
def a_rpt():
    """
    Mongo test fixture.
    Creates one rpt, then deletes it after test runs.
    """
    dbc.insert_doc(rpts.db_nm, rpts.RPT_COLLECTION, TEST_RPT)
    yield
    dbc.del_one(rpts.db_nm, rpts.RPT_COLLECTION,
                filters={rpts.QRY_STR: TEST_RPT[rpts.QRY_STR]})


def test_fetch_rpt(a_rpt):
    rec1 = dbc.fetch_one(rpts.db_nm, rpts.RPT_COLLECTION)
    rec_id = rpts.get_rpt_id(rec1)
    rec2 = rpts.fetch_rpt(rec_id)
    assert rec1 == rec2


def test_is_rpt_valid(a_rpt):
    rec1 = dbc.fetch_one(rpts.db_nm, rpts.RPT_COLLECTION,
                         filters={rpts.QRY_STR: TEST_RPT[rpts.QRY_STR]})
    assert rpts.is_rpt_valid(rpts.get_rpt_id(rec1))
