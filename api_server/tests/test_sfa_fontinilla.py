from http.client import (
    FORBIDDEN,
    NOT_FOUND,
    OK,
)

from unittest.mock import patch

from backendcore.security.auth_key import create_auth_key_hdr

import api_server.endpoints as ep
import api_server.apis as apis

from test_common.patch_locs import (
    IS_VALID_AUTH_KEY,
    SEC_MANAGER,
)


TEST_CLIENT = ep.app.test_client()


def test_crt_index_fields():
    resp = TEST_CLIENT.get(f'{ep.CRT_INDICES_FIELDS_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[apis.CRT_INDICES_FIELDS], dict)


def test_crt_index_form():
    resp = TEST_CLIENT.get(f'{ep.CRT_INDICES_FORM_W_NS}')
    assert resp.status_code == OK


def test_crt_index_add_form():
    resp = TEST_CLIENT.get(f'{ep.CRT_INDICES_ADD_FORM_W_NS}')
    assert resp.status_code == OK


CRT_INDICES_QUERY = 'sfa.fontinilla.query'
TERM = 'term'


@patch(IS_VALID_AUTH_KEY, autospec=True, return_value=True)
@patch(f'{CRT_INDICES_QUERY}.delete', autospec=True, return_value=True)
def test_crt_index_del(mock_valid_auth_key, mock_del_entry):
    """
    Can we successfully delete a crt_index entry?
    """
    TEST_JSON = {'pwd': 'fake pswd', TERM: 'fake_term'}
    resp = TEST_CLIENT.delete(f'{ep.CRT_INDICES_DELETE_W_NS}/fake_term',
                              json=TEST_JSON,
                              headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == OK


@patch(IS_VALID_AUTH_KEY, autospec=True, return_value=True)
@patch(f'{CRT_INDICES_QUERY}.delete', autospec=True, side_effect=ValueError)
def test_crt_index_del_bad_entry(mock_valid_auth_key, mock_del_entry):
    """
    Does trying to delete a non existant crt_index entry return a not found
    error?
    """
    TEST_JSON = {ep.PASSWORD: 'fake pswd', TERM: 'fake term'}
    resp = TEST_CLIENT.delete(f'{ep.CRT_INDICES_DELETE_W_NS}', json=TEST_JSON,
                              headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == NOT_FOUND


TEST_CODE = "1729"
TEST_CRT_INDICES_ENTRY = {
    'code': TEST_CODE,
}


@patch(IS_VALID_AUTH_KEY, autospec=True, return_value=False)
def test_crt_index_add_bad_auth(mock_valid_auth_key):
    """
    """
    resp = TEST_CLIENT.put(f'{ep.CRT_INDICES_ADD_W_NS}',
                           json=TEST_CRT_INDICES_ENTRY,
                           headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == FORBIDDEN


@patch(f'{CRT_INDICES_QUERY}.fetch_dict',
       return_value={'Mortgage-Backed Security': {'acronym': 'MBS',
                                                  'definition': 'any'}})
def test_crt_index_map(mock_fetch_dict):
    resp = TEST_CLIENT.get(f'{ep.CRT_INDICES_MAP_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[apis.CRT_INDICES], dict)


@patch(IS_VALID_AUTH_KEY, autospec=True, return_value=True)
@patch(f'{CRT_INDICES_QUERY}.update', autospec=True, return_value=True)
def test_crt_index_update(mock_valid_auth_key, mock_update_entry):
    """
    Can we successfull update an entry?
    """
    TEST_JSON = {ep.PASSWORD: 'Does not matter!', 'fld1': 'New def'}
    resp = TEST_CLIENT.put(f'{ep.CRT_INDICES_EDIT_W_NS}/term', json=TEST_JSON,
                           headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == OK


@patch(IS_VALID_AUTH_KEY, autospec=True, return_value=True)
@patch(f'{CRT_INDICES_QUERY}.update', autospec=True, return_value=False)
def test_crt_index_update_no_match(mock_valid_auth_key, mock_update_entry):
    """
    Does trying to update a non existant crt_index entry return a not found
    error?
    """
    TEST_JSON = {ep.PASSWORD: 'Does not matter!', 'fld1': 'New def'}
    resp = TEST_CLIENT.put(f'{ep.CRT_INDICES_EDIT_W_NS}/FAKE_TERM',
                           json=TEST_JSON,
                           headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == NOT_FOUND
