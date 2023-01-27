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

OTIOSE = 'otiose'

SAMPLE_SECT = {rpts.NAME: rpts.GRAPH, rpts.TEXT: 'Yo graph!',
               rpts.ENABLED: True}
SAMPLE_SECTS = [SAMPLE_SECT]
SAMPLE_SECT_W_EXTRA = {rpts.NAME: rpts.GRAPH, rpts.TEXT: 'Yo graph!',
                       rpts.ENABLED: True, OTIOSE: 'Not needed'}
SAMPLE_SECTS_W_EXTRA = [SAMPLE_SECT_W_EXTRA]

# We can do this globally here because it's not running on the server.
db_nm = dbc.setup_connection(dbc.API_DB)


@pytest.fixture(scope='function')
def sample_sects():
    return deepcopy(SAMPLE_SECTS)


@pytest.fixture(scope='function')
def rpt_sections():
    return rpts.RptSections(deepcopy(SAMPLE_SECTS))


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


def test_create_rpt_bad_params(sample_sects):
    with pytest.raises(ValueError):
        rpts.create_rpt('api_ids:200', GOOD_USER_ID, sample_sects)


def test_create_rpt_bad_user(sample_sects):
    with pytest.raises(ValueError):
        rpts.create_rpt(TEST_QRY_PARAMS, 'An invalid user id!',
                       sample_sects)


def test_create_rpt_bad_expire(sample_sects):
    with pytest.raises(ValueError):
        rpts.create_rpt(TEST_QRY_PARAMS, GOOD_USER_ID, sample_sects,
                        exp_date='An invalid date!')


def test_create_rpt_bad_rpt_dest(sample_sects):
    with pytest.raises(ValueError):
        rpts.create_rpt(TEST_QRY_PARAMS, GOOD_USER_ID, sample_sects,
                        rpt_dest='An invalid report destination!')


def test_create_rpt(sample_sects):
    ret = rpts.create_rpt(TEST_QRY_PARAMS, GOOD_USER_ID, sample_sects,
                          exp_date='2022/10/10')
    assert ret is not None
    dbc.del_one(db_nm, rpts.RPT_COLLECT,
                filters={rpts.QRY_PARAMS: TEST_RPT[rpts.QRY_PARAMS]})


def test_create_rpt_otiose_section():
    """
    Test we don't store sections that aren't valid.
    """
    rpt_id = rpts.create_rpt(TEST_QRY_PARAMS,
                             GOOD_USER_ID, SAMPLE_SECTS_W_EXTRA,
                             exp_date='2022/10/10')
    rpt = rpts.fetch_rpt(rpt_id)
    assert not rpts.is_section_in_rpt(rpt, OTIOSE)
    dbc.del_one(db_nm, rpts.RPT_COLLECT,
                filters={rpts.QRY_PARAMS: TEST_RPT[rpts.QRY_PARAMS]})


def test_create_rpt_w_bad_dest(sample_sects):
    dest = 'Not a good destination!'
    with pytest.raises(ValueError):
        rpts.create_rpt(TEST_QRY_PARAMS, GOOD_USER_ID, sample_sects,
                        rpt_dest=dest)


def test_create_rpt_w_good_dest(sample_sects):
    """
    We will just use the first destination returned by fetch_rpt_dests.
    """
    dests = rpts.fetch_rpt_dests()
    ret = rpts.create_rpt(TEST_QRY_PARAMS, GOOD_USER_ID, sample_sects,
                          rpt_dest=dests[0])
    assert ret is not None


def test_fetch_rpt(a_rpt):
    rec1 = dbc.fetch_one(db_nm, rpts.RPT_COLLECT)
    rpt_id = rpts.get_rpt_id(rec1)
    rec2 = rpts.fetch_rpt(rpt_id)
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


def test_rpt_sections_init(sample_sects):
    assert isinstance(rpts.RptSections(sample_sects), rpts.RptSections)


def test_rpt_sections_init_no_sections():
    """
    Can't pass an empty list of sections.
    """
    with pytest.raises(ValueError):
        rpts.RptSections([])


def test_rpt_sections_init_missing_name(sample_sects):
    del sample_sects[0][rpts.NAME]
    with pytest.raises(ValueError):
        rpts.RptSections(sample_sects)


def test_rpt_sections_init_missing_text(sample_sects):
    del sample_sects[0][rpts.TEXT]
    with pytest.raises(ValueError):
        rpts.RptSections(sample_sects)


def test_rpt_sections_init_missing_enabled(sample_sects):
    del sample_sects[0][rpts.ENABLED]
    with pytest.raises(ValueError):
        rpts.RptSections(sample_sects)


def test_rpt_sections_init_bad_enabled(sample_sects):
    sample_sects[0][rpts.ENABLED] = 17
    with pytest.raises(TypeError):
        rpts.RptSections(sample_sects)


def test_get_sections(rpt_sections):
    ret = rpt_sections.get_sections()
    assert isinstance(ret, list)
    assert len(ret) > 0


def test_create_sections(sample_sects):
    assert rpts.create_sections(sample_sects) == sample_sects
