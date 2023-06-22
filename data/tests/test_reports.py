"""
Test suite for stored reports.
"""

from copy import deepcopy
import os

import pytest
from unittest.mock import patch

import data.db_connect as dbc
import data.reports as rpts
import data.rpt_dest as rd

# The "bad" user needs to be in the db, but not have permission to write
# to a home page. This should be made more sophisticated down the road by
# adding the user in the test.
BAD_USER = 'fuzzygroup@gmail.com'
GOOD_USER = 'george123@mac.com'
GOOD_GRP = 'DMM'
TEST_QRY_PARAMS = 'api_ids=200'
OTIOSE = 'otiose'
BAD_ID = '0' * dbc.DB_ID_LEN

SAMPLE_SECT = {rpts.NAME: rpts.GRAPH, rpts.TEXT: 'Yo graph!',
               rpts.ENABLED: True}
SAMPLE_SECTS = [SAMPLE_SECT]
SAMPLE_SECT_W_EXTRA = {rpts.NAME: rpts.GRAPH, rpts.TEXT: 'Yo graph!',
                       rpts.ENABLED: True, OTIOSE: 'Not needed'}
SAMPLE_SECTS_W_EXTRA = [SAMPLE_SECT_W_EXTRA]

TEST_TITLE = 'Test report'
TEST_EXP_DATE = '2030/01/01'
TEST_RPT_DEST = 'TestDest'

TEST_RPT = {
    rpts.QRY_PARAMS: TEST_QRY_PARAMS,
    rpts.RPT_TITLE: TEST_TITLE,
    rpts.USER: GOOD_USER,
    rpts.EDIT_GRP: GOOD_GRP,
    rpts.CREATE_DATE: '2022/10/10',
    rpts.EXPIRE_DATE: None,
    rpts.SECTIONS: deepcopy(SAMPLE_SECTS),
    rpts.RPT_DEST: TEST_RPT_DEST,
}

# We can do this globally here because it's not running on the server.
db_nm = dbc.setup_connection(dbc.API_DB)


@pytest.fixture(scope='function')
def good_dest():
    return TEST_RPT_DEST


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
    # clear out other reports for the test user:
    dbc.del_many(db_nm, rpts.RPT_COLLECT, filters={rpts.USER: GOOD_USER})
    test_rpt = deepcopy(TEST_RPT)
    rpt_id = dbc.insert_doc(db_nm, rpts.RPT_COLLECT, test_rpt)
    yield rpt_id
    dbc.del_by_id(db_nm, rpts.RPT_COLLECT, rpt_id)


@pytest.fixture(scope='function')
def add_rpt():
    """
    Creates one rpt, then does NOT delete it after test runs,
    so we can test deletion!
    We deepcopy TEST_RPT so a test adding to the dict
    does not blow up other tests.
    """
    test_rpt = deepcopy(TEST_RPT)
    return dbc.insert_doc(db_nm, rpts.RPT_COLLECT, test_rpt)


def test_is_valid_editor(a_rpt):
    assert rpts.is_valid_editor(a_rpt, GOOD_USER)


def test_is_not_valid_editor(a_rpt):
    assert not rpts.is_valid_editor(a_rpt, BAD_USER)


@patch('user_data.user_exists', return_value=True)
def test_get_rpt_fields(mock_user_exists, sample_sects):
    ret = rpts._get_rpt_fields('api_ids=201', GOOD_USER, sample_sects,
                              TEST_TITLE)
    assert isinstance(ret, dict)


def test_create_rpt_bad_params(sample_sects):
    with pytest.raises(ValueError):
        rpts.create_rpt('api_ids:200', GOOD_USER, sample_sects, TEST_TITLE)


def test_create_rpt_bad_user(sample_sects):
    with pytest.raises(ValueError):
        rpts.create_rpt(TEST_QRY_PARAMS, 'An invalid user id!',
                       sample_sects, TEST_TITLE)


def test_create_rpt_empty_title(sample_sects):
    with pytest.raises(ValueError):
        rpts.create_rpt(TEST_QRY_PARAMS, GOOD_USER, sample_sects, '')


def test_create_rpt_bad_expire(sample_sects):
    with pytest.raises(ValueError):
        rpts.create_rpt(TEST_QRY_PARAMS, GOOD_USER, sample_sects,
                        TEST_TITLE,
                        exp_date='An invalid date!')


def test_create_rpt_bad_rpt_dest(sample_sects):
    with pytest.raises(ValueError):
        rpts.create_rpt(TEST_QRY_PARAMS, GOOD_USER, sample_sects,
                        TEST_TITLE,
                        rpt_dest='An invalid report destination!')


@patch('user_data.user_exists', return_value=True)
@patch('data.rpt_dest.is_valid_user', return_value=True)
def test_create_rpt(mock_user_exists, mock_is_valid_user, sample_sects):
    ret = rpts.create_rpt(TEST_QRY_PARAMS, GOOD_USER, sample_sects,
                          TEST_TITLE,
                          exp_date='2022/10/10')
    assert dbc.is_valid_id(ret)
    dbc.del_one(db_nm, rpts.RPT_COLLECT,
                filters={rpts.QRY_PARAMS: TEST_RPT[rpts.QRY_PARAMS]})


@patch('user_data.user_exists', return_value=True)
@patch('data.rpt_dest.is_valid_user', return_value=True)
def test_update_rpt(mock_user_exists, mock_is_valid_user, a_rpt, sample_sects):
    """
    This is a test of create_rpt().
    When the report already exists create updates it.
    """
    ret = rpts.create_rpt(TEST_QRY_PARAMS, GOOD_USER, sample_sects,
                        TEST_TITLE,
                        exp_date='2023/10/10')
    assert dbc.is_valid_id(ret)
    dbc.del_one(db_nm, rpts.RPT_COLLECT,
                filters={rpts.QRY_PARAMS: TEST_RPT[rpts.QRY_PARAMS]})


def test_is_section_in_rpt(a_rpt):
    rpt = rpts.fetch_rpt(a_rpt)
    assert rpts.is_section_in_rpt(rpt, rpts.GRAPH)


@patch('user_data.user_exists', return_value=True)
def test_create_rpt_otiose_section(mock_user_exists):
    """
    Test we don't store sections that aren't valid.
    """
    rpt_id = rpts.create_rpt(TEST_QRY_PARAMS,
                             GOOD_USER, SAMPLE_SECTS_W_EXTRA,
                             TEST_TITLE,
                             exp_date='2028/10/10')
    rpt = rpts.fetch_rpt(rpt_id)
    assert not rpts.is_section_in_rpt(rpt, OTIOSE)
    dbc.del_one(db_nm, rpts.RPT_COLLECT,
                filters={rpts.QRY_PARAMS: TEST_RPT[rpts.QRY_PARAMS]})


@patch('data.rpt_dest.rpt_dest_exists', return_value=False)
def test_create_rpt_w_bad_dest(mock_rpt_dest_exists, sample_sects):
    dest = 'Not a good destination!'
    with pytest.raises(ValueError):
        rpts.create_rpt(TEST_QRY_PARAMS, GOOD_USER, sample_sects,
                        TEST_TITLE, rpt_dest=dest)


@patch('user_data.user_exists', return_value=True)
@patch('data.rpt_dest.rpt_dest_exists', return_value=True)
@patch('data.rpt_dest.fetch_rpt_dest', return_value={rd.AUTH_USERS: []})
def test_create_rpt_w_bad_user(mock_user_exists, mock_rpt_dest_exists,
                               mock_fetch_rpt_dest, sample_sects):
    with pytest.raises(PermissionError):
        rpts.create_rpt(TEST_QRY_PARAMS, BAD_USER,
                        sample_sects,
                        TEST_TITLE,
                        rpt_dest=TEST_RPT_DEST,
                       )


@patch('user_data.user_exists', return_value=True)
@patch('data.rpt_dest.rpt_dest_exists', return_value=True)
@patch('data.rpt_dest.fetch_rpt_dest', return_value={rd.AUTH_USERS: [GOOD_USER]})
@patch('data.rpt_dest.is_valid_user', return_value=True)
def test_create_rpt_w_good_dest(mock_user_exists, mock_rpt_dest_exists,
                                mock_fetch_rpt_dest,
                                mock_is_valid_user, sample_sects):
    ret = rpts.create_rpt(TEST_QRY_PARAMS, GOOD_USER, sample_sects,
                          TEST_TITLE,
                          rpt_dest=TEST_RPT_DEST)
    assert ret is not None


def test_fetch_rpt(a_rpt):
    rec1 = dbc.fetch_one(db_nm, rpts.RPT_COLLECT)
    rpt_id = rpts.get_rpt_id(rec1)
    rec2 = rpts.fetch_rpt(rpt_id)
    assert rec1 == rec2


@patch('data.rpt_dest.rpt_dest_exists', return_value=True)
@patch('data.rpt_dest.fetch_rpt_dest', return_value={rd.AUTH_USERS: [GOOD_USER]})
def test_fetch_report_by_dest_nm(mock_rpt_dest_exists, mock_fetch_rpt_dest,
                                 a_rpt):
    assert rpts.fetch_rpt(TEST_RPT_DEST) is not None


def test_del_rpt(add_rpt):
    rec1 = dbc.fetch_one(db_nm, rpts.RPT_COLLECT)
    rpt_id = rpts.get_rpt_id(rec1)
    rpts.del_rpt(rpt_id)
    assert dbc.fetch_by_id(db_nm, rpts.RPT_COLLECT, rpt_id) is None


def test_del_rpt_bad_id():
    with pytest.raises(ValueError):
        rpts.del_rpt(BAD_ID)


def test_rpt_exists(a_rpt):
    assert rpts.rpt_exists(a_rpt)


def test_rpt_not_exists():
    assert not rpts.rpt_exists(BAD_ID)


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


def test_fetch_rpts_by_user(a_rpt):
    ret = rpts.fetch_rpts_by_user(GOOD_USER)
    assert isinstance(ret, list)
    assert len(ret) > 0


def test_fetch_rpts_by_no_user():
    ret = rpts.fetch_rpts_by_user(BAD_USER)
    assert isinstance(ret, list)
    assert len(ret) == 0


def test_fetch_rpts_by_edit_grp(a_rpt):
    ret = rpts.fetch_rpts_by_edit_grp(GOOD_GRP)
    assert isinstance(ret, list)
    assert len(ret) > 0


def test_fetch_rpts_by_no_edit_grp():
    ret = rpts.fetch_rpts_by_user('Not a group')
    assert isinstance(ret, list)
    assert len(ret) == 0
