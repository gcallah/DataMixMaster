from http.client import (
    FORBIDDEN,
    NOT_ACCEPTABLE,
    NOT_FOUND,
    OK,
    UNAUTHORIZED,
)

from unittest.mock import patch

import pytest

from backendcore.security.auth_key import create_auth_key_hdr

from test_common.patch_locs import (
    FETCH_ID_BY_AUTH_KEY,
    IS_PERMITTED,
    IS_VALID_AUTH_KEY,
)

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


def test_glossary_create_form():
    resp = TEST_CLIENT.get(f'{ep.GLOSSARY_CREATE_FORM_W_NS}')
    assert resp.status_code == OK


GLOSS_QUERY = 'glossary.query'


@pytest.mark.usefixtures('known_caller')
@patch(f'{GLOSS_QUERY}.delete', autospec=True, return_value=True)
@patch(IS_PERMITTED, autospec=True, return_value=True)
def test_del_glossary_entry(mock_is_permitted, mock_del_entry):
    """
    Can we successfully delete a glossary entry?
    """
    TEST_JSON = {TERM: 'fake_term'}
    resp = TEST_CLIENT.delete(f'{ep.GLOSSARY_DELETE_W_NS}/fake_term',
                              json=TEST_JSON,
                              headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == OK


@patch(f'{GLOSS_QUERY}.delete', autospec=True, side_effect=ValueError)
@patch(IS_PERMITTED, autospec=True, return_value=True)
def test_del_glossary_bad_entry(mock_is_permitted, mock_del_entry):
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


@pytest.mark.usefixtures('known_caller')
@patch(IS_PERMITTED, autospec=True, return_value=True)
def test_create_glossary(mock_is_permitted):
    """
    """
    resp = TEST_CLIENT.put(f'{ep.GLOSSARY_CREATE_W_NS}',
                           json=TEST_GLOSSARY_ENTRY,
                           headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == OK
    gqry.delete(TEST_TERM)


@patch(f'{GLOSS_QUERY}.fetch_dict',
       return_value={'Mortgage-Backed Security': {'acronym': 'MBS',
                                                  'definition': 'any'}})
def test_glossary_map(mock_fetch_dict):
    resp = TEST_CLIENT.get(f'{ep.GLOSSARY_MAP_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.GLOSSARY_MAP], dict)


@pytest.mark.usefixtures('known_caller')
@patch(IS_PERMITTED, autospec=True, return_value=True)
@patch(f'{GLOSS_QUERY}.update', autospec=True, return_value=True)
def test_update_glossary(mock_is_permitted, mock_update_entry):
    """
    Can we successfull update an entry?
    """
    TEST_JSON = {ep.PASSWORD: 'Does not matter!', DEFINITION: 'New def'}
    resp = TEST_CLIENT.put(f'{ep.GLOSSARY_UPDATE_W_NS}/term', json=TEST_JSON,
                           headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == OK


@pytest.mark.usefixtures('known_caller')
@patch(IS_PERMITTED, autospec=True, return_value=True)
@patch(f'{GLOSS_QUERY}.update', autospec=True, return_value=False)
def test_update_glossary_no_match(mock_is_permitted, mock_update_entry):
    """
    Does trying to update a non existant glossary entry return a not found
    error?
    """
    TEST_JSON = {ep.PASSWORD: 'Does not matter!', DEFINITION: 'New def'}
    resp = TEST_CLIENT.put(f'{ep.GLOSSARY_UPDATE_W_NS}/FAKE_TERM',
                           json=TEST_JSON,
                           headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == NOT_FOUND


def test_update_glossary_no_auth_key():
    """
    Is a write without an auth key refused with 401 (not a 500)?
    """
    resp = TEST_CLIENT.put(f'{ep.GLOSSARY_UPDATE_W_NS}/term',
                           json={DEFINITION: 'New def'})
    assert resp.status_code == UNAUTHORIZED


@patch(FETCH_ID_BY_AUTH_KEY, autospec=True, return_value=None)
def test_create_glossary_unknown_auth_key(mock_fetch_id):
    """
    Is an auth key that belongs to no user refused with 401, without
    echoing the key back?
    """
    resp = TEST_CLIENT.put(f'{ep.GLOSSARY_CREATE_W_NS}',
                           json=TEST_GLOSSARY_ENTRY,
                           headers=create_auth_key_hdr('secret key'))
    assert resp.status_code == UNAUTHORIZED
    assert 'secret key' not in resp.get_data(as_text=True)


@pytest.mark.usefixtures('known_caller')
@patch(IS_PERMITTED, autospec=True, return_value=False)
def test_del_glossary_not_permitted(mock_is_permitted):
    """
    Is a known caller without permission refused with 403? DELETE sends no
    JSON body, which must not matter.
    """
    resp = TEST_CLIENT.delete(f'{ep.GLOSSARY_DELETE_W_NS}/fake_term',
                              headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == FORBIDDEN
