"""
This file contains the tests for our app's endpoints.
"""
from copy import deepcopy
from http import HTTPStatus
from http.client import OK, NOT_FOUND, FORBIDDEN, NOT_ACCEPTABLE, BAD_REQUEST
from http.client import CONFLICT
import html5lib
import csv
import random
from io import StringIO

from unittest.mock import patch
import pytest

from backendcore.env.env_utils import is_cicd_env

import api_data.api_query as aqry

from api_server.apis.api_data import NUM_RESULTS

from common.constants import (
    DB_ID_LEN,
    END_DATE,
    START_DATE,
)
import common.time_fmts as tfmt

import data.freq as frq
import data.rpt_query as rqry
import data.servers as svr
import user_data.users as usr

import datasource.missing_data as md

from geo_data.state_yearly_query import (
    TEST_STATE_YR,
    TEST_STATE_CODE,
    TEST_YEAR,
)

from hmda.state_query import TEST_LOANS
from hmda.aggr_query import TEST_AGGRS

from report.data_set import TEST_DS1, TEST_DS1_FREQ
from report.rpt_form import API_IDS
from security.auth_key import create_auth_key_hdr
import security.password as pw

from api_server.apis.bibliography import (
    AUTHORS,
    TITLE,
    KEYWORDS,
)
import bibliography.query as bqry
import api_server.endpoints as ep
from api_server.consts import (
    ACCESS_TOKEN,
    AMIS,
    AMI_FIELDS,
    HMDA_ACCESS_TOKEN,
)
from api_server.apis.hmda_data import (
    HMDA_FIELDS,
    MORT_AGGRS,
    MORTGAGES,
)
from api_server.apis.glossary import (
    ACRONYM,
    TERM,
    DEFINITION
)
import glossary.query as gqry
from api_server.apis.journal import (
    TEXT,
)
from journal.manuscripts.query import (
    TEST_MANU
)

from security.sec_manager import GOOD_PROTOCOL

KOUKOU_API = 'CSVURL1576134195'
TEST_CLIENT = ep.app.test_client()

GOOD_API_ID = '1201'
BAD_API_ID = 'AVeryVeryBadAPIID!'

TEST_RPT_ID = '1' * DB_ID_LEN


def gen_email():
    return f'name{str(random.randint(0, BIG_INT))}@erols.com'


def signup_w_email(email=None):
    args = deepcopy(ep.SAMPLE_SIGNUP_FLDS)
    args[ep.EMAIL] = gen_email() if not email else email
    return args


def get_test_dset():
    return deepcopy(TEST_DS1)


def add_access_token():
    return f"{ACCESS_TOKEN}={HMDA_ACCESS_TOKEN}"


@pytest.fixture(scope='function')
def temp_rpt():
    """
    Creates a saved report for a test, and then deletes it.
    """
    rpt_id = rqry.create_rpt(GOOD_RPT_QRY, GOOD_RPT_EMAIL, rqry.GOOD_SECTIONS,
                             rpt_title='Test title!')
    yield rpt_id
    rqry.del_rpt(rpt_id)


@pytest.fixture(scope='function')
def a_rpt():
    """
    Creates a saved report for a test.
    Useful for testing deletion endpoint.
    """
    rpt_id = rqry.create_rpt(GOOD_RPT_QRY, GOOD_RPT_EMAIL, rqry.GOOD_SECTIONS,
                             rpt_title='Test title!')
    return rpt_id


@pytest.fixture
def a_user_email():
    """
    Creates a user and returns the user's email.
    """
    args = signup_w_email()
    ep.signup(args[ep.EMAIL], args[ep.PASSWORD], args[ep.FIRST_NAME],
              args[ep.LAST_NAME], args.get(ep.ORG))
    yield args[ep.EMAIL]
    usr.del_user(args[ep.EMAIL])


another_user_email = a_user_email


def test_hello_get():
    """
    See if get request on Hello works.
    """
    resp_json = TEST_CLIENT.get(ep.HELLO).get_json()
    assert isinstance(resp_json['message'], str)


def test_hello_post():
    """
    See if post request on Hello works.
    """
    resp_json = TEST_CLIENT.post(ep.HELLO).get_json()
    assert isinstance(resp_json['message'], str)


def test_endpoints():
    """
    Test that the "endpoints" endpoint works.
    """
    resp = TEST_CLIENT.get(f'{ep.ENDPOINTS}/{ep.LIST}')
    resp_json = resp.get_json()
    for endpt in ep.VALID_ENDPOINTS:
        assert endpt in resp_json[ep.ENDPOINT_STR]


def test_endpoints_map():
    """
    Test that the endpoint map is a dictionary.
    """
    resp_json = TEST_CLIENT.get(f'{ep.ENDPOINTS}/{ep.MAP}').get_json()
    assert isinstance(resp_json[ep.EP_MAP_KEY], dict)


def test_jtext_fields():
    resp = TEST_CLIENT.get(f'{ep.JTEXT_FIELDS_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.JOURNAL_TEXT_FIELDS], dict)


def test_jtext_form():
    resp = TEST_CLIENT.get(f'{ep.JTEXT_FORM_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.JOURNAL_TEXT_FORM], list)


def test_jtext_map():
    resp = TEST_CLIENT.get(f'{ep.JTEXT_MAP_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.JOURNAL_TEXT_MAP], dict)


TEST_JTEXT_ENTRY = {
    TEXT: 'Some text',
    ep.EDITOR: 'gcallah@mac.com',
}


JOURNAL_TEXT = 'journal.text'
JOURNAL_TEXT_QUERY = f'{JOURNAL_TEXT}.query'
JOURNAL_TEXT_UPDATE = f'{JOURNAL_TEXT_QUERY}.update'


@patch('security.sec_manager.is_valid_auth_key', autospec=True, return_value=True)
@patch(f'{JOURNAL_TEXT_UPDATE}', return_value=True, autospec=True)
def test_jtext_update(mock_valid_auth_key, mock_update):
    resp = TEST_CLIENT.put(f'{ep.JTEXT_EDIT_W_NS}/some_title',
                           json=TEST_JTEXT_ENTRY,
                           headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == OK


@patch('security.sec_manager.is_valid_auth_key', autospec=True, return_value=True)
def test_jtext_update_missing_text(mock_valid_auth_key):
    resp = TEST_CLIENT.put(f'{ep.JTEXT_EDIT_W_NS}/some_title',
                           json={ep.EDITOR: 'gcallah@mac.com'},
                           headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == NOT_ACCEPTABLE


@patch('security.sec_manager.is_valid_auth_key', autospec=True, return_value=True)
def test_jtext_update_missing_editor(mock_valid_auth_key):
    resp = TEST_CLIENT.put(f'{ep.JTEXT_EDIT_W_NS}/some_title',
                           json={TEXT: 'Some text'},
                           headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == FORBIDDEN


@patch('security.sec_manager.is_valid_auth_key', autospec=True, return_value=True)
@patch(f'{JOURNAL_TEXT_UPDATE}', side_effect=ValueError, autospec=True)
def test_jtext_update_no_such_title(mock_valid_auth_key, mock_update):
    resp = TEST_CLIENT.put(f'{ep.JTEXT_EDIT_W_NS}/some_title',
                           json=TEST_JTEXT_ENTRY,
                           headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == NOT_FOUND


def test_jmanu_fields():
    resp = TEST_CLIENT.get(f'{ep.MANU_FIELDS_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.JOURNAL_MANU_FIELDS], dict)


def test_jmanu_add_form():
    resp = TEST_CLIENT.get(f'{ep.MANU_ADD_FORM_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.JOURNAL_MANU_ADD_FORM], list)


JOURNAL_MANU = 'journal.manuscripts'
JMANU_QUERY = f'{JOURNAL_MANU}.query'

@patch('security.sec_manager.is_valid_auth_key', autospec=True, return_value=True)
@patch(f'{JMANU_QUERY}.add', return_value=True, autospec=True)    
def test_jmanu_add(mock_valid_auth, mock_update):
    resp = TEST_CLIENT.put(f'{ep.MANU_ADD_W_NS}',
                           json=TEST_MANU,
                           headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == OK


@patch(f'{JMANU_QUERY}.fetch_dict',
    return_value={"Journal manuscript map": {
        "string": {
            "code": "string",
            "title": "string",
            "wcount": "string",
            "authors": "string",
            "text": "string",
            "abstract": "string"}
        }
    }
)
def test_jmanu_map(mock_fetch_dict):
    resp = TEST_CLIENT.get(f'{ep.MANU_MAP_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.JOURNAL_MANU_MAP], dict)


def test_jmanu_status_map():
    resp = TEST_CLIENT.get(f'{ep.MANU_STATUS_MAP_W_NS}')
    assert isinstance(resp.json[ep.JOURNAL_MANU_STATUS_MAP], dict)


def test_jmanu_fetch_status():
    resp = TEST_CLIENT.get(f'{ep.MANU_FETCH_STATUS_W_NS}/submitted')
    assert isinstance(resp.json, dict)


def test_glossary_fields():
    resp = TEST_CLIENT.get(f'{ep.GLOSSARY_FIELDS_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.GLOSSARY_FIELDS], dict)


def test_glossary_form():
    resp = TEST_CLIENT.get(f'{ep.GLOSSARY_FORM_W_NS}')
    assert resp.status_code == OK


def test_glossary_add_form():
    resp = TEST_CLIENT.get(f'{ep.GLOSSARY_ADD_FORM_W_NS}')
    assert resp.status_code == OK


GLOSS_QUERY = 'glossary.query'


@patch('security.sec_manager.is_valid_auth_key', autospec=True, return_value=True)
@patch(f'{GLOSS_QUERY}.delete', autospec=True, return_value=True)
def test_del_glossary_entry(mock_valid_auth_key, mock_del_entry):
    """
    Can we successfully delete a glossary entry?
    """
    TEST_JSON = {ep.PASSWORD: 'fake pswd', TERM: 'fake_term'}
    resp = TEST_CLIENT.delete(f'{ep.GLOSSARY_DELETE_W_NS}/fake_term',
                              json=TEST_JSON,
                              headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == OK


@patch('security.sec_manager.is_valid_auth_key', autospec=True, return_value=True)
@patch(f'{GLOSS_QUERY}.delete', autospec=True, side_effect=ValueError)
def test_del_glossary_bad_entry(mock_valid_auth_key, mock_del_entry):
    """
    Does trying to delete a non existant glossary entry return a not found
    error?
    """
    TEST_JSON = {ep.PASSWORD: 'fake pswd', TERM: 'fake term'}
    resp = TEST_CLIENT.delete(f'{ep.GLOSSARY_DELETE_W_NS}', json=TEST_JSON,
                              headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == NOT_FOUND


TEST_TERM = "Test term"
TEST_GLOSSARY_ENTRY = {
    TERM: TEST_TERM,
    ACRONYM: "TT",
    DEFINITION: "A fake term for testing",
}


@patch('security.sec_manager.is_valid_auth_key', autospec=True, return_value=True)
@patch(f'{GLOSS_QUERY}.is_valid_phrase', return_value=True, autospec=True)
def test_add_glossary(mock_valid_auth_key, mock_phrase_ok):
    """
    """
    resp = TEST_CLIENT.put(f'{ep.GLOSSARY_ADD_W_NS}', json=TEST_GLOSSARY_ENTRY,
                              headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == OK
    gqry.delete(TEST_TERM, "fake password")


@patch(f'{GLOSS_QUERY}.fetch_dict',
       return_value={'Mortgage-Backed Security': {'acronym': 'MBS',
                                                  'definition': 'any'}})
def test_glossary_map(mock_fetch_dict):
    resp = TEST_CLIENT.get(f'{ep.GLOSSARY_MAP_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.GLOSSARY_MAP], dict)


@patch('security.sec_manager.is_valid_auth_key', autospec=True, return_value=True)
@patch(f'{GLOSS_QUERY}.is_valid_phrase', return_value=False, autospec=True)
def test_update_glossary_bad_phrase(mock_valid_auth_key, mock_phrase_ok):
    """
    """
    resp = TEST_CLIENT.put(f'{ep.GLOSSARY_EDIT_W_NS}/term',
                           json=TEST_GLOSSARY_ENTRY,
                           headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == NOT_ACCEPTABLE


@patch('security.sec_manager.is_valid_auth_key', autospec=True, return_value=True)
@patch(f'{GLOSS_QUERY}.update', autospec=True, return_value=True)
def test_update_glossary(mock_valid_auth_key, mock_update_entry):
    """
    Can we successfull update an entry?
    """
    TEST_JSON = {ep.PASSWORD: 'Does not matter!', DEFINITION: 'New def'}
    resp = TEST_CLIENT.put(f'{ep.GLOSSARY_EDIT_W_NS}/term', json=TEST_JSON,
                           headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == OK


@patch('security.sec_manager.is_valid_auth_key', autospec=True, return_value=True)
@patch(f'{GLOSS_QUERY}.update', autospec=True, return_value=False)
def test_update_glossary_no_match(mock_valid_auth_key, mock_update_entry):
    """
    Does trying to update a non existant glossary entry return a not found
    error?
    """
    TEST_JSON = {ep.PASSWORD: 'Does not matter!', DEFINITION: 'New def'}
    resp = TEST_CLIENT.put(f'{ep.GLOSSARY_EDIT_W_NS}/FAKE_TERM',
                           json=TEST_JSON,
                           headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == NOT_FOUND


"""
Canadian province tests.
"""


def test_get_can_prov_fields():
    resp = TEST_CLIENT.get(f'{ep.CAN_PROV_FIELDS_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.CAN_PROV_FIELDS], dict)


@patch('geo_data.can_prov_form.get_form', return_value=[])
def test_get_can_prov_form(mock_get_form):
    resp = TEST_CLIENT.get(f'{ep.CAN_PROV_FORM_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.CAN_PROV_FORM], list)


@patch('geo_data.can_prov_query.fetch_dict',
       return_value={'QC': {'name': 'Quebec'}})
def test_can_prov_map(mock_fetch_dict):
    resp = TEST_CLIENT.get(f'{ep.CAN_PROV_MAP_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.CAN_PROVS], dict)


"""
Canadian region tests.
"""


def test_get_can_region_fields():
    resp = TEST_CLIENT.get(f'{ep.CAN_REGION_FIELDS_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.CAN_REGION_FIELDS], dict)


@patch('geo_data.can_region_form.get_form', return_value=[])
def test_get_can_region_form(mock_get_form):
    resp = TEST_CLIENT.get(f'{ep.CAN_REGION_FORM_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.CAN_REGION_FORM], list)


@patch('geo_data.can_region_query.fetch_dict',
       return_value={'QUE': {'code': 'QUE', 'name': 'Quebec'}})
def test_can_region_map(mock_fetch_dict):
    resp = TEST_CLIENT.get(f'{ep.CAN_REGION_MAP_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.CAN_REGIONS], dict)


"""
US Census Tract tests.
"""


def test_census_tract_fields():
    resp = TEST_CLIENT.get(f'{ep.CENSUS_TRACT_FIELDS_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.CENSUS_TRACT_FIELDS], dict)


@patch('geo_data.census_tract_form.get_form', autospec=True, return_value=[])
def test_census_tract_form(mock_get_form):
    resp = TEST_CLIENT.get(f'{ep.CENSUS_TRACT_FORM_W_NS}')
    assert resp.status_code == OK


@patch('geo_data.census_tract_query.fetch_by_code',
       autospec=True,
       return_value={'census_tract': '99999', 'state': 'CT'})
def test_retrieve_ctract_by_code(mock_fetch_census_tract):
    resp = TEST_CLIENT.get(f'{ep.CENSUS_TRACT_RETRIEVE_W_NS}/<99999>')
    assert resp.status_code == OK


@patch('geo_data.county_query.fetch_by_code',
       autospec=True,
       return_value={'fips': '99999', 'state': 'CT'})
def test_retrieve_county_by_fips(mock_fetch_county):
    resp = TEST_CLIENT.get(f'{ep.USCNT_RETRIEVE_W_NS}/<99999>')
    assert resp.status_code == OK


@patch('geo_data.county_query.fetch_by_code',
       autospec=True,
       return_value=None)
def test_retrieve_county_by_bad_fips(mock_fetch_county):
    resp = TEST_CLIENT.get(f'{ep.USCNT_RETRIEVE_W_NS}/<fake_fips>')
    assert resp.status_code == NOT_FOUND


"""
USDivision tests.
"""


@patch('geo_data.division_form.get_form',
       autospec=True,
       return_value=[])
def test_get_division_form(mock_get_form):
    resp = TEST_CLIENT.get(f'{ep.USDIVISION_FORM_W_NS}')
    assert resp.status_code == OK


def test_get_division_fields():
    resp = TEST_CLIENT.get(f'{ep.USDIVISION_FIELDS_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.USDIVISION_FIELDS], dict)


@patch('geo_data.division_query.fetch_dict',
       return_value={'NEWENG': {'name': 'New England'}})
def test_division_map(mock_fetch_dict):
    resp = TEST_CLIENT.get(f'{ep.USDIVISION_MAP_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.USDIVISIONS], dict)


"""
USRegion tests.
"""


def test_get_region_fields():
    resp = TEST_CLIENT.get(f'{ep.USREGION_FIELDS_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.USREGION_FIELDS], dict)


@patch('geo_data.region_form.get_form', return_value=[])
def test_get_region_form(mock_get_form):
    resp = TEST_CLIENT.get(f'{ep.USREGION_FORM_W_NS}')
    assert resp.status_code == OK


@patch('geo_data.region_query.fetch_dict',
       return_value={'NE': {'name': 'Northeast'}})
def test_region_map(mock_fetch_dict):
    resp = TEST_CLIENT.get(f'{ep.USREGION_MAP_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.USREGIONS], dict)


"""
State tests.
"""


def test_state_yearly_fields():
    resp = TEST_CLIENT.get(f'{ep.USSTATE_YR_FLDS_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.USSTATE_YR_FIELDS], dict)


@patch('geo_data.state_yearly_query.fetch_by_key',
       return_value=TEST_STATE_YR,
       autospec=True)
def test_state_balance_rpt(mock_fetch_by_key):
    resp = TEST_CLIENT.get(f'{ep.USSTATE_YR_BALANCE_RPT_W_NS}/{TEST_STATE_CODE}/{TEST_YEAR}')
    assert resp.status_code == OK
    assert isinstance(resp.json, dict)


@patch('geo_data.state_yearly_query.fetch_by_key',
       return_value=TEST_STATE_YR,
       autospec=True)
def test_state_debt_rpt(mock_fetch_by_key):
    resp = TEST_CLIENT.get(f'{ep.USSTATE_YR_DEBT_RPT_W_NS}/{TEST_STATE_CODE}/{TEST_YEAR}')
    assert resp.status_code == OK
    assert isinstance(resp.json, dict)


@patch('geo_data.state_yearly_query.state_yearly_debt_rpt',
       return_value=TEST_STATE_YR,
       autospec=True)
def test_state_yearly_debt_rpt(mock_fetch_yearly_debt_rpt):
    resp = TEST_CLIENT.get(f'{ep.USSTATE_YR_YRLY_DEBT_RPT_W_NS}/{TEST_STATE_CODE}')
    assert resp.status_code == OK
    assert isinstance(resp.json, dict)


@patch('geo_data.state_yearly_query.fetch_by_key',
       return_value=TEST_STATE_YR,
       autospec=True)
def test_state_deliq_rpt(mock_fetch_by_key):
    resp = TEST_CLIENT.get(f'{ep.USSTATE_YR_DELIQ_RPT_W_NS}/{TEST_STATE_CODE}/{TEST_YEAR}')
    # print(f'{ep.USSTATE_YR_DELIQ_RPT_W_NS}/{TEST_STATE_CODE}/{TEST_YEAR}')
    assert resp.status_code == OK
    assert isinstance(resp.json, dict)


@patch('geo_data.state_yearly_query.state_yearly_deliq_rpt',
       return_value=TEST_STATE_YR,
       autospec=True)
def test_state_yearly_deliq_rpt(mock_fetch_by_key):
    resp = TEST_CLIENT.get(f'{ep.USSTATE_YR_YRLY_DELIQ_RPT_W_NS}/{TEST_STATE_CODE}')
    assert resp.status_code == OK
    assert isinstance(resp.json, dict)


@patch('geo_data.state_form.get_form', return_value=[])
def test_get_state_form(mock_get_form):
    resp = TEST_CLIENT.get(f'{ep.USSTATE_FORM_W_NS}')
    assert resp.status_code == OK


def test_get_state_fields():
    resp = TEST_CLIENT.get(f'{ep.USSTATE_FIELDS_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.USSTATE_FIELDS], dict)


@patch('geo_data.state_query.fetch_dict',
       return_value={'NE': {'name': 'Nebraska'}})
def test_state_map(mock_fetch_states_as_dict):
    resp = TEST_CLIENT.get(f'{ep.USSTATE_MAP_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.USSTATES], dict)


@patch('geo_data.state_query.fetch_by_code',
       return_value={'code': 'CT', 'name': 'Connecticut'})
def test_retrieve_state_by_code(mock_fetch_state):
    resp = TEST_CLIENT.get(f'{ep.USSTATE_RETRIEVE_W_NS}/<CT>')
    assert resp.status_code == OK


@patch('geo_data.state_query.fetch_by_code',
       return_value=None)
def test_retrieve_state_by_bad_code(mock_fetch_state):
    resp = TEST_CLIENT.get(f'{ep.USSTATE_RETRIEVE_W_NS}/<JR>')
    assert resp.status_code == NOT_FOUND


@patch('geo_data.ami_form.get_form', return_value=[])
def test_get_ami_form(mock_get_form):
    resp = TEST_CLIENT.get(f'{ep.AMI_FORM_W_NS}')
    assert resp.status_code == OK


def test_get_ami_fields():
    resp = TEST_CLIENT.get(f'{ep.AMI_FIELDS_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[AMI_FIELDS], dict)


@patch('geo_data.ami_query.fetch_list', return_value=[])
def test_get_ami_list(mock_fetch_amis):
    resp = TEST_CLIENT.get(f'{ep.AMI_LIST_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[AMIS], list)


SOME_CSV = 'Year,Value\n2021,19'


@patch('data.time_series.fetch_time_series', return_value=SOME_CSV)
def test_get_dmm_data(mock_fetch_time_series):
    resp = TEST_CLIENT.get(f'{ep.DMM_DATA_W_NS}/some_data_id')
    assert resp.status_code == OK


@patch('data.time_series.fetch_time_series', return_value=None)
def test_get_dmm_data_bad_series(mock_fetch_time_series):
    resp = TEST_CLIENT.get(f'{ep.DMM_DATA_W_NS}/some_data_id')
    assert resp.status_code == NOT_FOUND


def test_get_hmda_field_list():
    resp = TEST_CLIENT.get(f'{ep.HMDA_FIELDS_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[HMDA_FIELDS], dict)


@patch('hmda.aggr_form.get_form', return_value=[])
def test_get_hmda_aggr_form(mock_get_form):
    resp = TEST_CLIENT.get(f'{ep.HMDA_AGGR_FORM_W_NS}')
    assert resp.status_code == OK


@patch('hmda.aggr_query.fetch_aggr_data', return_value=TEST_AGGRS)
def test_get_hmda_aggr_map(mock_fetch_aggrs):
    url = f'{ep.HMDA_AGGR_MAP_W_NS}?fields=loan_amount'
    url += '&states=AK&'
    url += add_access_token()
    resp = TEST_CLIENT.get(url)
    assert resp.status_code == OK
    assert isinstance(resp.json[MORT_AGGRS], list)


@patch('hmda.state_query_form.get_form', return_value=[])
def test_get_hmda_state_form(mock_get_form):
    resp = TEST_CLIENT.get(f'{ep.HMDA_STATE_FORM_W_NS}')
    assert resp.status_code == OK


@patch('hmda.state_query.fetch_loans', return_value=TEST_LOANS)
@patch('geo_data.state_query.state_exists', return_value=True)
def test_get_hmda_state_list(mock_fetch_loans, mock_state_exists):
    url = f'{ep.HMDA_STATE_LIST_W_NS}/CT/2021?'
    url += add_access_token()
    resp = TEST_CLIENT.get(url)
    assert resp.status_code == OK
    assert isinstance(resp.json[MORTGAGES], list)


@patch('geo_data.state_query.state_exists', return_value=False)
def test_get_hmda_state_list_bad_state(mock_state_exists):
    url = f'{ep.HMDA_STATE_LIST_W_NS}/ZZ/2021?'
    url += add_access_token()
    resp = TEST_CLIENT.get(url)
    assert resp.status_code == NOT_FOUND


def test_keytypes_map():
    """
    Test that the keytype map is a dictionary.
    """
    resp_json = TEST_CLIENT.get(f'{ep.KEY_TYPES_W_NS}/{ep.MAP}').get_json()
    assert isinstance(resp_json[ep.KEYTYPE_MAP], dict)


def test_missing_data_map():
    resp_json = TEST_CLIENT.get(f'{ep.MISSING_DATA_W_NS}/{ep.MAP}').get_json()
    for mdata in resp_json[ep.MISSING_DATA_MAP]:
        assert md.is_valid(mdata)


def test_rpt_list():
    resp = TEST_CLIENT.get(f'{ep.LIST_RPT_W_NS}/gcallah@mac.com')
    assert resp.status_code == OK


def test_rpt_dest_list():
    url = f'{ep.RPT_DESTS_W_NS}/{ep.LIST}'
    resp_json = TEST_CLIENT.get(url).get_json()
    assert isinstance(resp_json[ep.RPT_DEST_STR], list)


def test_rpt_dest_list_w_auth():
    url = f'{ep.RPT_DESTS_W_NS}/{ep.AUTH_USERS}/{ep.LIST}'
    resp_json = TEST_CLIENT.get(url).get_json()
    assert isinstance(resp_json[ep.RPT_DEST_STR], list)


@patch('security.sec_manager.is_valid_user', autospec=True, return_value=True)
def test_servers_map(patch_is_valid_user):
    resp = TEST_CLIENT.get(f'{ep.SERVERS_W_NS}/{ep.MAP}?email=gcallah@mac.com',
                           headers=create_auth_key_hdr('fake auth'))
    resp_json = resp.get_json()
    for server in resp_json[ep.SERVERS_KEY]:
        assert svr.is_valid_server(server)


@patch('security.sec_manager.is_valid_user', autospec=True, return_value=False)
def test_servers_map_forbidden(patch_is_valid_user):
    resp = TEST_CLIENT.get(f'{ep.SERVERS_W_NS}/{ep.MAP}?email=BADMAIL',
                           headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == FORBIDDEN


STYPE_MAP_EP = f'{ep.STYPES_W_NS}/{ep.MAP}'
# Tests should not assume values are in DB!
YEARLY_DS = KOUKOU_API
MONTHLY_DS = '138'
QUARTERLY_DS = 'GFDEGDQ188S'


def test_freqs_map():
    resp_json = TEST_CLIENT.get(f'{STYPE_MAP_EP}').get_json()
    for st in resp_json[ep.STYPE_MAP]:
        assert frq.is_valid_freq(st)


@patch('api_data.api_query.get_ds_freq', return_value=TEST_DS1_FREQ)
def test_freqs_map_w_1_freq(patch_get_freq):
    """
    If we have one ID, only that data set's freq should be included.
    """
    resp_json = (
        TEST_CLIENT.get(f'{STYPE_MAP_EP}?api_ids=NO_MATTER').get_json())
    for freq in resp_json[ep.STYPE_MAP]:
        assert freq == aqry.get_ds_freq(TEST_DS1_FREQ)


@patch('api_data.api_query.get_ds_freq', side_effect=[frq.ANNUALLY,
                                                      frq.MONTHLY,
                                                      frq.DAILY])
def test_freqs_map_w_many_freqs(patch_get_freq):
    """
    If we have many IDs, every data set's freq should be included.
    """
    correct_freqs = [frq.ANNUALLY, frq.MONTHLY, frq.DAILY]
    resp_json = (
        TEST_CLIENT.get(f'{STYPE_MAP_EP}?api_ids=DOES,NOT,MATTER').get_json())
    for freq in resp_json[ep.STYPE_MAP]:
        assert freq in correct_freqs


"""
Enum endpoints.
"""


TEST_CATS = [
    {'cat_code': 'AGRIC', 'cat_name': 'Agriculture'},
    {'cat_code': 'POLLU', 'cat_name': 'Air and Water Pollution'},
    {'cat_code': 'AIRTR', 'cat_name': 'Airline Industry'},
    {'cat_code': 'AUTOM', 'cat_name': 'Automotive Industry'},
    {'cat_code': 'CYCLE', 'cat_name': 'Business Cycle'},
]


@patch('api_data.cat_query.fetch_list', return_value=TEST_CATS)
def test_cat_map(mock_cats):
    resp = TEST_CLIENT.get(ep.CATS_W_NS)
    cats = resp.get_json()
    assert isinstance(cats, dict)
    for cat in cats:
        assert isinstance(cats[cat], str)


TEST_FACTS = [
    {'code': 'MISC', 'name': 'Miscellaneous'},
    {'code': 'LEGA', 'name': 'Legal'},
    {'code': 'ENVI', 'name': 'Environment'},
]


@patch('api_data.factor_query.fetch_list', return_value=TEST_FACTS)
def test_fact_map(mock_facts):
    resp = TEST_CLIENT.get(f'{ep.FACTS_W_NS}/{ep.MAP}')
    assert resp.status_code == OK
    facts = resp.get_json()
    assert isinstance(facts, dict)
    for fact in facts:
        assert isinstance(facts[fact], str)


@patch('api_data.factor_query.fetch_list', return_value=TEST_FACTS)
def test_fact_list(mock_facts):
    resp = TEST_CLIENT.get(f'{ep.FACTS_W_NS}/{ep.LIST}')
    assert resp.status_code == OK
    facts = resp.get_json()
    flist = facts[ep.FACTORS]
    assert isinstance(flist, list)
    for fact in flist:
        assert isinstance(fact, dict)


"""
External API endpoints.
"""


@patch('api_data.cat_query.exists', return_value=True)
def test_apis_summary(mock_cat_exists):
    """
    Test returning an API dict.
    """
    resp = TEST_CLIENT.get(f'{ep.API_DATA}/{NUM_RESULTS}=10')
    resp_json = resp.get_json()
    assert isinstance(resp_json, dict)
    assert len(resp_json) > 0  # should have at least 1 ds!


def test_apis_summary_list():
    """
    Test returning an API list.
    """
    resp = TEST_CLIENT.get(f'{ep.API_DATA}/{ep.LIST}')
    resp_json = resp.get_json()
    assert isinstance(resp_json[ep.API_PRE], list)
    assert len(resp_json) > 0  # should have at least 1 ds!


@patch('api_data.cat_query.exists', return_value=True)
@patch('report.create_report', return_value=ValueError('test'))
def test_api_not_found(mock_cat_exists, mock_create_rpt):
    """
    Check if user selected API that doesn't exist raises an error.
    Right now, we are raising 406, but we probably want to make that
    404... so let's just test not OK for now!
    """
    result = TEST_CLIENT.get(f'{ep.CREATE_RPT_W_NS}?{API_IDS}={BAD_API_ID}')
    assert result.status_code != OK


@patch('api_data.api_query.get_data_source_data', return_value='Some data')
def test_get_api_data(mock_get_data_source_data):
    """
    Test that we can fetch the "raw" data from a data source.
    """
    resp = TEST_CLIENT.get(f'{ep.API_DATA}/{ep.DATA}/{KOUKOU_API}')
    assert resp.status_code == OK


@patch('api_data.api_query.get_data_source_data',
       return_value=None)
def test_get_api_data_bad_api(mock_get_data_source_data):
    """
    Test that we get the right error back fetching a 'bad' data source.
    """
    resp = TEST_CLIENT.get(f'{ep.API_DATA}/{ep.DATA}/BadAPI')
    assert resp.status_code == NOT_FOUND


@patch('api_data.api_query.fetch_by_key',
       return_value={'Some json': {'fld': 1}})
def test_get_api_info(mock_fetch_by_key):
    """
    Test that we can fetch the info about a data source.
    """
    resp = TEST_CLIENT.get(f'{ep.API_DATA}/{KOUKOU_API}')
    assert resp.status_code == OK


@patch('api_data.api_query.fetch_by_key',
       return_value=None)
def test_get_api_info_no_such_api(mock_fetch_by_key):
    """
    Test that we can fetch the info about a data source.
    """
    resp = TEST_CLIENT.get(f'{ep.API_DATA}/NoSuchAPI')
    assert resp.status_code == NOT_FOUND


@patch('report.create_report.fetch_data',
       return_value=TEST_DS1, autospec=True)
def test_get_api_by_id(mock_fetch_data):
    """
    Test that we can fetch from a single api from GET /fetch_data
    We are getting rate throttled sometimes, so:
    """
    resp = TEST_CLIENT.get(f'{ep.CREATE_RPT_W_NS}?{API_IDS}={KOUKOU_API}')
    assert resp.status_code == OK


@patch('report.create_report.fetch_data',
       return_value=TEST_DS1, autospec=True)
def test_get_date_range(mock_fetch_data):
    resp = TEST_CLIENT.get(f'{ep.DATE_RANGE_W_NS}?{API_IDS}={KOUKOU_API}')
    assert resp.status_code == OK
    resp_json = resp.get_json()
    assert ep.DATE_RANGE_NM in resp_json
    start_date = resp_json[ep.DATE_RANGE_NM][START_DATE]
    end_date = resp_json[ep.DATE_RANGE_NM][END_DATE]
    assert start_date is None or tfmt.is_valid_date(start_date)
    assert end_date is None or tfmt.is_valid_date(end_date)


def test_get_date_range_no_apis():
    resp = TEST_CLIENT.get(f'{ep.DATE_RANGE_W_NS}?{API_IDS}=')
    assert resp.status_code == BAD_REQUEST


"""
Data source endpoints.
"""


def test_dsrc_fields():
    resp = TEST_CLIENT.get(f'{ep.DSRC_FIELDS_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.DSRC_FIELDS], dict)


def test_dsrc_form():
    resp = TEST_CLIENT.get(f'{ep.DSRC_FORM_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.DSRC_FORM], list)


recip_flds = {
    ep.USER_ID: 'some_email@mac.com',
    ep.RECIP_EMAIL: 'fred@sunsetpark.com',
}


@patch('user_data.users.add_rpt_recip', return_value=recip_flds)
def test_add_recip(mock_add_rpt_recip):
    resp = TEST_CLIENT.post(ep.ADD_RECIP_W_NS, json=recip_flds)
    assert resp.status_code == OK


@patch('user_data.users.add_rpt_recip', return_value=None)
def test_add_recip_bad_user(mock_add_rpt_recip):
    resp = TEST_CLIENT.post(ep.ADD_RECIP_W_NS, json=recip_flds)
    assert resp.status_code == NOT_ACCEPTABLE


@patch('user_data.users.replace_rpt_recips', return_value=recip_flds)
def test_replace_recips(mock_replace_rpt_recips):
    """
    Tests replacing a user's mailing list.
    """
    resp = TEST_CLIENT.post(ep.REPLACE_RECIPS_W_NS, json=recip_flds)
    assert resp.status_code == OK


@patch('user_data.users.replace_rpt_recips', return_value=None)
def test_replace_recips_invalid_user(mock_replace_rpt_recips):
    resp = TEST_CLIENT.post(ep.REPLACE_RECIPS_W_NS, json=recip_flds)
    assert resp.status_code == NOT_ACCEPTABLE


@patch('user_data.users.get_rpt_recips',
       return_value=['user1@dmm.com', 'user2@dmm.com'])
def test_list_recips(mock_get_rpt_recips):
    """
    Tests listing a user's mailing list.
    """
    resp = TEST_CLIENT.get(f'{ep.LIST_RECIP_W_NS}/some_user@dmm.com')
    assert resp.status_code == OK
    assert len(resp.json) == 2


@patch('user_data.users.get_rpt_recips', return_value=[])
def test_list_recips_no_recip(mock_get_rpt_recips):
    """
    Tests listing a user's mailing list when they have no associated recipients
    After initially creating an account they should have an empty mailing list
    """
    resp = TEST_CLIENT.get(f'{ep.LIST_RECIP_W_NS}/some_user@dmm.com')
    assert resp.json == []


@patch('user_data.users.get_rpt_recips', return_value=None)
def test_list_recips_bad_user(mock_get_rpt_recips):
    """
    Tests listing a user's mailing list when they have no associated recipients
    After initially creating an account they should have an empty mailing list
    """
    resp = TEST_CLIENT.get(f'{ep.LIST_RECIP_W_NS}/some_user@dmm.com')
    assert resp.status_code == NOT_FOUND


@patch('report.create_report.fetch_data',
       autospec=True,
       return_value=get_test_dset())
def test_csv_fetch(mock_handle_fetch_req):
    if is_cicd_env():
        assert True
    else:
        resp = TEST_CLIENT.get(
            f'{ep.CREATE_RPT_W_NS}?{API_IDS}={KOUKOU_API}&fmt=csv')
        assert resp.status_code == OK
        f = StringIO(str(resp.get_data()))
        # let's try to run it through the csv reader:
        reader = csv.reader(f)
        for row in reader:
            assert isinstance(row, list)


@pytest.mark.skip("We don't do any HTML fetching at present.")
def test_html_fetch():
    if is_cicd_env():
        assert True
    else:
        resp = TEST_CLIENT.get(
            f'{ep.CREATE_RPT_W_NS}?{API_IDS}={KOUKOU_API}&fmt=html')
        assert resp.status_code == OK
        parser = html5lib.HTMLParser(strict=True)
        # The parser will raise an exception for bad HTML.
        parser.parse(resp.get_data())


BAD_ID = '0' * DB_ID_LEN


def test_is_not_valid_ed():
    """
    Test that we get FORBIDDEN for a bad report / user combo.
    """
    resp = TEST_CLIENT.get(
        f'{ep.IS_VALID_ED_W_NS}?{ep.RPT_ID}={BAD_ID}&{ep.USER}=BadUser')
    assert resp.status_code == FORBIDDEN


GOOD_RPT_DICT = {
    rqry.USER: 'gcallah@mac.com',
    rqry.QRY_PARAMS: f'api_ids={GOOD_API_ID}',
    rqry.RPT_TITLE: 'Test title',
    rqry.SECTIONS: rqry.GOOD_SECTIONS
}


@patch("data.rpt_query.create_rpt", return_value=TEST_RPT_ID)
def test_save_report(mock_create_rpt):
    """
    Tests saving a report.
    """
    resp = TEST_CLIENT.post(ep.SAVE_RPT_W_NS, json=GOOD_RPT_DICT)
    assert resp.status_code == OK


@patch("data.rpt_query.create_rpt", side_effect=ValueError())
def test_save_report_bad_id(mock_create_rpt):
    """
    Tests saving a report.
    """
    rpt_flds = {
        rqry.USER: 'gcallah@mac.com',
        rqry.QRY_PARAMS: f'api_ids={BAD_API_ID}',
        rqry.RPT_TITLE: 'Test title',
        rqry.SECTIONS: rqry.GOOD_SECTIONS
    }
    resp = TEST_CLIENT.post(ep.SAVE_RPT_W_NS, json=rpt_flds)
    assert resp.status_code == NOT_ACCEPTABLE


GOOD_RPT_QRY = f'api_ids={GOOD_API_ID}'
GOOD_RPT_EMAIL = 'gcallah@mac.com'


@patch("data.rpt_query.fetch_rpt", autospec=True, return_value=GOOD_RPT_DICT)
@patch("report.create_report.fetch_data",
       autospec=True,
       return_value=get_test_dset())
def test_retrieve_report(mock_fetch_rpt, mock_fetch_data):
    """
    Can we successfully retrieve a report we have saved?
    """
    resp = TEST_CLIENT.get(f'{ep.RETRIEVE_RPT_W_NS}/{TEST_RPT_ID}')
    assert resp.status_code == OK


def test_retrieve_report_bad_id():
    """
    Do we get the right status code if the report doesn't exist?
    """
    resp = TEST_CLIENT.get(f'{ep.RETRIEVE_RPT_W_NS}/{BAD_ID}')
    assert resp.status_code == NOT_FOUND


@patch("data.rpt_query.del_rpt", autospec=True, return_value=0)
def test_del_report(mock_del_rpt):
    """
    Can we successfully delete a report?
    """
    resp = TEST_CLIENT.delete(f'{ep.DELETE_RPT_W_NS}/{a_rpt}')
    assert resp.status_code == OK


@patch("data.rpt_query.del_rpt", autospec=True, side_effect=ValueError)
def test_del_bad_report(mock_del_rpt):
    """
    Do we return NOT_FOUND when trying to delete a report that
    has not been saved?
    """
    resp = TEST_CLIENT.delete(f'{ep.DELETE_RPT_W_NS}/{BAD_ID}')
    assert resp.status_code == NOT_FOUND


@patch("security.sec_manager.fetch_by_key", autospec=True,
       return_value=GOOD_PROTOCOL)
def test_retrieve_protocol(mock_fetch_by_key):
    """
    Can we successfully fetch a protocol?
    """
    resp = TEST_CLIENT.get(f'{ep.SEC_MANAGER_RETRIEVE_W_NS}/a_good_protocol')
    assert resp.status_code == OK


@patch("security.sec_manager.fetch_by_key", autospec=True, return_value=None)
def test_retrieve_protocol_not_there(mock_fetch_by_key):
    """
    Do we return NOT_FOUND when trying to fetch a protocol that
    does not exist?
    """
    resp = TEST_CLIENT.get(f'{ep.SEC_MANAGER_RETRIEVE_W_NS}/a_bad_protocol')
    assert resp.status_code == NOT_FOUND


@patch("security.sec_manager.is_valid_user", autospec=True, return_value=True)
def test_security_manager_is_valid_user(mock_is_valid_user):
    url = ep.SEC_MANAGER_IS_VALID_W_NS
    resp = TEST_CLIENT.get(f'{url}/a_protocol/a_action/a_user')
    assert resp.status_code == OK
    assert resp.json[ep.IS_VALID]


@patch("security.sec_manager.is_valid_user", autospec=True, return_value=False)
def test_security_manager_is_not_valid_user(mock_is_valid_user):
    url = ep.SEC_MANAGER_IS_VALID_W_NS
    resp = TEST_CLIENT.get(f'{url}/a_protocol/a_action/invalid_user')
    assert resp.status_code == OK
    assert not resp.json[ep.IS_VALID]


# big enough we're never going to get it twice in our lives:
BIG_INT = 1000000000


def test_404():
    """
    Tests that we properly return a 404 status code if a url we don't use
    is invoked.
    """
    resp = TEST_CLIENT.get('/aCrazyURLWeWouldNeverUseForOurSite')
    assert resp.status_code == NOT_FOUND


def test_signup():
    """
    Tests if a signup that ought to be good is successful.
    We must get an auth_key back.
    """
    args = signup_w_email()
    resp = TEST_CLIENT.post(ep.SIGNUP_W_NS, json=args)
    assert resp.status_code == OK
    assert ep.AUTH_KEY in resp.json
    assert isinstance(resp.json[ep.AUTH_KEY], str)


def test_signup_dup_user(a_user_email):
    args = signup_w_email(email=a_user_email)
    resp = TEST_CLIENT.post(ep.SIGNUP_W_NS, json=args)
    assert resp.status_code == CONFLICT


def test_login_success(a_user_email):
    """
    Tests if a login that ought to be good is successful.
    We must get an auth_key back.
    """
    email = a_user_email
    login_flds = {
        ep.EMAIL: email,
        ep.PASSWORD: ep.SAMPLE_PASSWORD,
    }
    resp = TEST_CLIENT.post(ep.LOGIN_W_NS, json=login_flds)
    assert resp.status_code == OK
    assert ep.AUTH_KEY in resp.json
    assert isinstance(resp.json[ep.AUTH_KEY], str)


def test_login_failure(a_user_email):
    """
    A bad password should give us a failed login.
    """
    email = a_user_email
    login_flds = {
        ep.EMAIL: email,
        ep.PASSWORD: 'incorrect_password',
    }
    resp = TEST_CLIENT.post(ep.LOGIN_W_NS, json=login_flds)
    assert resp.status_code == HTTPStatus.UNAUTHORIZED


def test_req_pw_reset(a_user_email):
    """
    Test if a registered email can request a password reset.
    """
    email = a_user_email
    resp = TEST_CLIENT.get(f'{ep.PW_RESET_TOK_W_NS}/{email}')
    assert resp.status_code == OK


def test_req_pw_reset_not_ok():
    """
    An invalid email should fail a password reset request.
    """
    resp = TEST_CLIENT.get(f'{ep.PW_RESET_TOK_W_NS}/bad_email')
    assert resp.status_code == NOT_ACCEPTABLE


def test_pw_reset_ok(a_user_email):
    """
    Tests if a password reset request with a properly created reset token works
    """
    email = a_user_email
    tok = pw.create_pw_reset_token(email)
    reset_flds = {
        ep.USER_ID: email,
        ep.NEW_PW: 'test',
        ep.PW_RESET_TOK: tok,
    }
    resp = TEST_CLIENT.patch(ep.RESET_PW_W_NS, json=reset_flds)
    assert resp.status_code == OK


def test_pw_reset_bad_email(a_user_email):
    """
    Tests if a password reset request with an invalid email fails
    """
    email = a_user_email
    tok = pw.create_pw_reset_token(email)
    reset_flds = {
        ep.USER_ID: 'invalid email',
        ep.NEW_PW: 'test',
        ep.PW_RESET_TOK: tok,
    }
    resp = TEST_CLIENT.patch(ep.RESET_PW_W_NS, json=reset_flds)
    assert resp.status_code == NOT_ACCEPTABLE


def test_pw_reset_bad_token(a_user_email):
    """
    Tests if a password reset request with an invalid email fails
    """
    email = a_user_email
    pw.create_pw_reset_token(email)
    reset_flds = {
        ep.USER_ID: email,
        ep.NEW_PW: 'test',
        ep.PW_RESET_TOK: 'invalid_token',
    }
    resp = TEST_CLIENT.patch(ep.RESET_PW_W_NS, json=reset_flds)
    assert resp.status_code == NOT_ACCEPTABLE


def test_pw_reset_other_token(a_user_email, another_user_email):
    """
    Tests if a password reset request with a different users reset token fails
    """
    email1 = a_user_email
    email2 = another_user_email
    pw.create_pw_reset_token(email1)
    tok2 = pw.create_pw_reset_token(email2)
    reset_flds = {
        ep.USER_ID: email1,
        ep.NEW_PW: 'test',
        ep.PW_RESET_TOK: tok2,
    }
    resp = TEST_CLIENT.patch(ep.RESET_PW_W_NS, json=reset_flds)
    assert resp.status_code == NOT_ACCEPTABLE


def test_valid_key(a_user_email):
    """
    Tests if the auth_key returned from a login returns a valid key
    """
    login_flds = {
        ep.EMAIL: a_user_email,
        ep.PASSWORD: ep.SAMPLE_PASSWORD,
    }
    auth_key = TEST_CLIENT.post(ep.LOGIN_W_NS, json=login_flds).json
    resp = TEST_CLIENT.get(ep.VALID_KEY_W_NS, json={ep.USER_ID: a_user_email},
                           headers=auth_key)
    assert resp.status_code == OK


def test_missing_valid_key(a_user_email):
    """
    Tests if the sending a request to key validation without a key
    in the header returns UNAUTHORIZED
    """
    resp = TEST_CLIENT.get(ep.VALID_KEY_W_NS)
    assert resp.status_code == HTTPStatus.UNAUTHORIZED


def test_invalid_key(a_user_email):
    """
    Tests if the auth_key returned from a login returns a valid key
    """
    resp = TEST_CLIENT.get(ep.VALID_KEY_W_NS,
                           headers=create_auth_key_hdr('invalid key'),
                           json={ep.USER_ID: a_user_email})
    assert resp.status_code == HTTPStatus.UNAUTHORIZED


"""
Adding an API.
"""

TEST_API_DATA = aqry.TEST_API_FLDS


@patch('api_data.cat_query.exists', return_value=True, autospec=True)
@patch('security.sec_manager.is_action_ok', return_value=True, autospec=True)
@patch('security.feature_password.phrase_ok', return_value=True, autospec=True)
def test_add_api(mock_exists, mock_is_action_ok, mock_phrase_ok):
    aqry.empty_cache()
    resp = TEST_CLIENT.put(f'{ep.ADD_API_W_NS}/FRED',
                           headers=create_auth_key_hdr('some key'),
                           json=TEST_API_DATA)
    assert resp.status_code == OK


def test_biblio_form():
    resp = TEST_CLIENT.get(ep.BIBLIO_FORM_W_NS)
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.BIBLIO_FORM], list)


def test_biblio_fields():
    resp = TEST_CLIENT.get(ep.BIBLIO_FIELDS_W_NS)
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.BIBLIO_FIELDS], dict)


BIBLIO_QUERY = 'bibliography.query'


@patch(f'{BIBLIO_QUERY}.fetch_dict',
       return_value={'Mortgage-Backed Security': {'_id': '214788vshkdjkch198nc',
                                                  'title': 'A fake bibliography'}})
def test_bibliography_map(mock_fetch_dict):
    resp = TEST_CLIENT.get(f'{ep.BIBLIO_MAP_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.BIBLIO_MAP], dict)


def test_bibliography_add_form():
    resp = TEST_CLIENT.get(f'{ep.BIBLIO_ADD_FORM_W_NS}')
    assert resp.status_code == OK


@patch('security.sec_manager.is_valid_auth_key', autospec=True, return_value=True)
@patch(f'{BIBLIO_QUERY}.delete', autospec=True, return_value=True)
def test_del_bibliography_entry(mock_valid_auth_key, mock_del_entry):
    """
    Can we successfully delete a bibliography entry?
    """
    TEST_JSON = {ep.PASSWORD: 'fake pswd', bqry.MONGO_ID: 'fake ID'}
    resp = TEST_CLIENT.delete(f'{ep.BIBLIO_DELETE_W_NS}/fake%20ID',
                              json=TEST_JSON,
                              headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == OK


@patch('security.sec_manager.is_valid_auth_key', autospec=True, return_value=True)
@patch(f'{BIBLIO_QUERY}.delete', autospec=True, return_value=False)
def test_del_bibliography_bad_entry(mock_valid_auth_key, mock_del_entry):
    """
    Does trying to delete a non existent biblio entry return a not found
    error?
    """
    TEST_JSON = {ep.PASSWORD: 'fake pswd', bqry.MONGO_ID: 'fake ID'}
    resp = TEST_CLIENT.delete(f'{ep.BIBLIO_DELETE_W_NS}/fake%20ID',
                              json=TEST_JSON,
                              headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == NOT_FOUND


TEST_TITLE = "Test title"
TEST_AUTHORS = "Fake author"
TEST_KEYWORDS = "Test,Keywords"
TEST_BIBLIO_ENTRY = {
    TITLE: TEST_TITLE,
    AUTHORS: TEST_AUTHORS,
    KEYWORDS: TEST_KEYWORDS,
}


@patch('security.sec_manager.is_valid_auth_key', autospec=True, return_value=True)
@patch(f'{BIBLIO_QUERY}.is_valid_phrase', return_value=True)
def test_add_bibliography(mock_valid_auth_key, mock_phrase_ok):
    """
    """
    resp = TEST_CLIENT.put(f'{ep.BIBLIO_ADD_W_NS}', json=TEST_BIBLIO_ENTRY,
                           headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == OK
    srch = bqry.search_by_authors_keywords_title(authors=TEST_AUTHORS)
    _id = list(srch.keys())[0]
    bqry.delete(_id, "fake password")


TEST_BIBLIO_EDIT_JSON = {ep.PASSWORD: 'Does not matter!', bqry.TITLE: 'Fake title'}


@patch('security.sec_manager.is_valid_auth_key', autospec=True, return_value=True)
@patch(f'{BIBLIO_QUERY}.update', autospec=True, return_value=True)
def test_edit_bibliography(mock_valid_auth_key, mock_edit_entry):
    """
    Can we successfull edit an entry?
    """
    resp = TEST_CLIENT.put(f'{ep.BIBLIO_EDIT_W_NS}/fake_id',
                           json=TEST_BIBLIO_EDIT_JSON,
                           headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == OK


@patch('security.sec_manager.is_valid_auth_key', autospec=True, return_value=True)
@patch(f'{BIBLIO_QUERY}.update', autospec=True, return_value=False)
def test_edit_bibliography_no_match(mock_valid_auth_key, mock_edit_entry):
    """
    Does trying to edit a non existant bibliography entry return a not found
    error?
    """
    resp = TEST_CLIENT.put(f'{ep.BIBLIO_EDIT_W_NS}/fake_id',
                           json=TEST_BIBLIO_EDIT_JSON,
                           headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == NOT_FOUND
