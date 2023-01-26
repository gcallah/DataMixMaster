from copy import deepcopy

import pytest

import data.db_connect as dbc
import data.rpt_dest as rd


TEST_DEST = 'TestDest'
TEST_USER = 'test@test.com'
TEST_RPT_DEST = {rd.DEST_NM: TEST_DEST, rd.AUTH_USER: TEST_USER}

# We can do this globally here because it's not running on the server.
db_nm = dbc.setup_connection(dbc.API_DB)


@pytest.fixture(scope='function')
def a_rpt_dest():
    """
    Creates one rpt, then deletes it after test runs.
    We deepcopy TEST_RPT so a test adding to the dict
    does not blow up other tests.
    """
    test_rpt = deepcopy(TEST_RPT_DEST)
    dbc.insert_doc(db_nm, rd.RPT_DEST_COLLECT, test_rpt)
    yield
    dbc.del_one(db_nm, rd.RPT_DEST_COLLECT, filters=TEST_RPT_DEST)


def test_rpt_dest_exists(a_rpt_dest):
    assert rd.rpt_dest_exists(TEST_DEST)


def test_rpt_dest_not_exists(a_rpt_dest):
    assert not rd.rpt_dest_exists('Not a good report destination!')


def test_create_rpt_dest():
    ret = rd.create_rpt_dest(TEST_DEST, TEST_USER)
    assert ret is not None
    dbc.del_one(db_nm, rd.RPT_DEST_COLLECT, filters=TEST_RPT_DEST)


def test_create_dup_rpt_dest(a_rpt_dest):
    with pytest.raises(ValueError):
        rd.create_rpt_dest(TEST_DEST, TEST_USER)


def test_rpt_dest_fetch(a_rpt_dest):
    assert rd.fetch_rpt_dest(TEST_DEST) is not None

