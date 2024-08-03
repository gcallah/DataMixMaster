from http.client import (
    # FORBIDDEN,
    NOT_ACCEPTABLE,
    NOT_FOUND,
    OK,
)

from unittest.mock import patch

from backendcore.security.auth_key import create_auth_key_hdr

import api_server.endpoints as ep

from api_server.apis.glossary import (
    ACRONYM,
    TERM,
    DEFINITION
)
import glossary.query as gqry


TEST_CLIENT = ep.app.test_client()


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

SEC_MANAGER = 'backendcore.security.sec_manager'


@patch(f'{SEC_MANAGER}.is_valid_auth_key',
       autospec=True, return_value=True)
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


@patch(f'{SEC_MANAGER}.is_valid_auth_key',
       autospec=True, return_value=True)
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


@patch(f'{SEC_MANAGER}.is_valid_auth_key',
       autospec=True, return_value=True)
@patch(f'{GLOSS_QUERY}.is_valid_phrase', return_value=True, autospec=True)
def test_add_glossary(mock_valid_auth_key, mock_phrase_ok):
    """
    """
    resp = TEST_CLIENT.put(f'{ep.GLOSSARY_ADD_W_NS}',
                           json=TEST_GLOSSARY_ENTRY,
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


@patch(f'{SEC_MANAGER}.is_valid_auth_key',
       autospec=True, return_value=True)
@patch(f'{GLOSS_QUERY}.is_valid_phrase', return_value=False, autospec=True)
def test_update_glossary_bad_phrase(mock_valid_auth_key, mock_phrase_ok):
    """
    """
    resp = TEST_CLIENT.put(f'{ep.GLOSSARY_EDIT_W_NS}/term',
                           json=TEST_GLOSSARY_ENTRY,
                           headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == NOT_ACCEPTABLE


@patch(f'{SEC_MANAGER}.is_valid_auth_key',
       autospec=True, return_value=True)
@patch(f'{GLOSS_QUERY}.update', autospec=True, return_value=True)
def test_update_glossary(mock_valid_auth_key, mock_update_entry):
    """
    Can we successfull update an entry?
    """
    TEST_JSON = {ep.PASSWORD: 'Does not matter!', DEFINITION: 'New def'}
    resp = TEST_CLIENT.put(f'{ep.GLOSSARY_EDIT_W_NS}/term', json=TEST_JSON,
                           headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == OK


@patch(f'{SEC_MANAGER}.is_valid_auth_key',
       autospec=True, return_value=True)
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
