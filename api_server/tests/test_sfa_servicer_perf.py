from http.client import (
    FORBIDDEN,
    NOT_ACCEPTABLE,
    NOT_FOUND,
    OK,
)

from unittest.mock import patch

from backendcore.security.auth_key import create_auth_key_hdr

import sfa.risk_span.servicer_perf.query as tqry

import api_server.endpoints as ep
import api_server.apis as apis

from test_common.patch_locs import (
    SEC_MANAGER,
)



TEST_CLIENT = ep.app.test_client()


def test_template_fields():
    resp = TEST_CLIENT.get(f'{ep.SERVICER_PERF_FIELDS_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[apis.SERVICER_PERF_FIELDS], dict)


def test_template_form():
    resp = TEST_CLIENT.get(f'{ep.SERVICER_PERF_FORM_W_NS}')
    assert resp.status_code == OK


def test_template_add_form():
    resp = TEST_CLIENT.get(f'{ep.SERVICER_PERF_ADD_FORM_W_NS}')
    assert resp.status_code == OK


SERVICER_PERF_QUERY = 'sfa.risk_span.servicer_perf.query'
TERM = 'term'


@patch(f'{SEC_MANAGER}.is_valid_auth_key',
       autospec=True, return_value=True)
@patch(f'{SERVICER_PERF_QUERY}.delete', autospec=True, return_value=True)
def test_template_del(mock_valid_auth_key, mock_del_entry):
    """
    Can we successfully delete a template entry?
    """
    TEST_JSON = {'pwd': 'fake pswd', TERM: 'fake_term'}
    resp = TEST_CLIENT.delete(f'{ep.SERVICER_PERF_DELETE_W_NS}/fake_term',
                              json=TEST_JSON,
                              headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == OK


@patch(f'{SEC_MANAGER}.is_valid_auth_key',
       autospec=True, return_value=True)
@patch(f'{SERVICER_PERF_QUERY}.delete', autospec=True, side_effect=ValueError)
def test_template_del_bad_entry(mock_valid_auth_key, mock_del_entry):
    """
    Does trying to delete a non existant template entry return a not found
    error?
    """
    TEST_JSON = {ep.PASSWORD: 'fake pswd', TERM: 'fake term'}
    resp = TEST_CLIENT.delete(f'{ep.SERVICER_PERF_DELETE_W_NS}', json=TEST_JSON,
                              headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == NOT_FOUND


TEST_CODE = "1729"
TEST_SERVICER_PERF_ENTRY = {
    'code': TEST_CODE,
}


@patch(f'{SEC_MANAGER}.is_valid_auth_key',
       autospec=True, return_value=False)
def test_template_add_bad_auth(mock_valid_auth_key):
    """
    """
    resp = TEST_CLIENT.put(f'{ep.SERVICER_PERF_ADD_W_NS}',
                           json=TEST_SERVICER_PERF_ENTRY,
                           headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == FORBIDDEN


@patch(f'{SERVICER_PERF_QUERY}.fetch_dict',
       return_value={'Mortgage-Backed Security': {'acronym': 'MBS',
                                                  'definition': 'any'}})
def test_template_map(mock_fetch_dict):
    resp = TEST_CLIENT.get(f'{ep.SERVICER_PERF_MAP_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[apis.SERVICER_PERFS], dict)


@patch(f'{SEC_MANAGER}.is_valid_auth_key',
       autospec=True, return_value=True)
@patch(f'{SERVICER_PERF_QUERY}.update', autospec=True, return_value=True)
def test_template_update(mock_valid_auth_key, mock_update_entry):
    """
    Can we successfull update an entry?
    """
    TEST_JSON = {ep.PASSWORD: 'Does not matter!', 'fld1': 'New def'}
    resp = TEST_CLIENT.put(f'{ep.SERVICER_PERF_EDIT_W_NS}/term', json=TEST_JSON,
                           headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == OK


@patch(f'{SEC_MANAGER}.is_valid_auth_key',
       autospec=True, return_value=True)
@patch(f'{SERVICER_PERF_QUERY}.update', autospec=True, return_value=False)
def test_template_update_no_match(mock_valid_auth_key, mock_update_entry):
    """
    Does trying to update a non existant template entry return a not found
    error?
    """
    TEST_JSON = {ep.PASSWORD: 'Does not matter!', 'fld1': 'New def'}
    resp = TEST_CLIENT.put(f'{ep.SERVICER_PERF_EDIT_W_NS}/FAKE_TERM',
                           json=TEST_JSON,
                           headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == NOT_FOUND
