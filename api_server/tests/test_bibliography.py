from http.client import (
    FORBIDDEN,
    NOT_FOUND,
    OK,
    UNAUTHORIZED,
)

from unittest.mock import patch

import pytest

from backendcore.security.auth_key import create_auth_key_hdr

from test_common.patch_locs import (
    IS_PERMITTED,
    SEC_MANAGER,
)

import api_server.endpoints as ep

from api_server.apis.bibliography import (
    AUTHORS,
    TITLE,
    KEYWORDS,
)
import bibliography.query as bqry

TEST_CLIENT = ep.app.test_client()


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
       return_value={'MBS': {'_id': '214788vshkdjkch198nc',
                             'title': 'A fake bibliography'}})
def test_bibliography_map(mock_fetch_dict):
    resp = TEST_CLIENT.get(f'{ep.BIBLIO_MAP_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.BIBLIO_MAP], dict)


def test_bibliography_create_form():
    resp = TEST_CLIENT.get(f'{ep.BIBLIO_CREATE_FORM_W_NS}')
    assert resp.status_code == OK


@pytest.mark.usefixtures('known_caller')
@patch(f'{BIBLIO_QUERY}.delete', autospec=True, return_value=True)
@patch(IS_PERMITTED, autospec=True, return_value=True)
def test_del_bibliography_entry(mock_is_permitted, mock_del_entry):
    """
    Can we successfully delete a bibliography entry?
    """
    TEST_JSON = {ep.PASSWORD: 'fake pswd', bqry.OBJ_ID_NM: 'fake ID'}
    resp = TEST_CLIENT.delete(f'{ep.BIBLIO_DELETE_W_NS}/fake%20ID',
                              json=TEST_JSON,
                              headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == OK


@pytest.mark.usefixtures('known_caller')
@patch(f'{BIBLIO_QUERY}.delete', autospec=True, return_value=False)
@patch(IS_PERMITTED, autospec=True, return_value=True)
def test_del_bibliography_bad_entry(mock_is_permitted, mock_del_entry):
    """
    Does trying to delete a non existent biblio entry return a not found
    error?
    """
    TEST_JSON = {ep.PASSWORD: 'fake pswd', bqry.OBJ_ID_NM: 'fake ID'}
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


@pytest.mark.usefixtures('known_caller')
@patch(IS_PERMITTED, autospec=True, return_value=True)
def test_create_bibliography(mock_valid_auth_key):
    """
    """
    resp = TEST_CLIENT.put(f'{ep.BIBLIO_CREATE_W_NS}', json=TEST_BIBLIO_ENTRY,
                           headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == OK
    result = bqry.search_by_author(TEST_AUTHORS)
    _id = list(result.keys())[0]
    bqry.delete(_id)


TEST_BIBLIO_UPDATE_JSON = {ep.PASSWORD: 'Does not matter!',
                           bqry.TITLE: 'Fake title'}


@pytest.mark.usefixtures('known_caller')
@patch(f'{BIBLIO_QUERY}.update', autospec=True, return_value=True)
@patch(IS_PERMITTED, autospec=True, return_value=True)
def test_update_bibliography(mock_is_permitted, mock_update_entry):
    """
    Can we successfull update an entry?
    """
    resp = TEST_CLIENT.put(f'{ep.BIBLIO_UPDATE_W_NS}/fake_id',
                           json=TEST_BIBLIO_UPDATE_JSON,
                           headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == OK


@pytest.mark.usefixtures('known_caller')
@patch(IS_PERMITTED, autospec=True, return_value=True)
@patch(f'{BIBLIO_QUERY}.update', autospec=True, return_value=False)
def test_update_bibliography_no_match(mock_is_permitted, mock_update_entry):
    """
    Does trying to update a non existant bibliography entry return a not found
    error?
    """
    resp = TEST_CLIENT.put(f'{ep.BIBLIO_UPDATE_W_NS}/fake_id',
                           json=TEST_BIBLIO_UPDATE_JSON,
                           headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == NOT_FOUND


def test_update_bibliography_no_auth_key():
    """
    Is a write without an auth key refused with 401 (not a 500)?
    """
    resp = TEST_CLIENT.put(f'{ep.BIBLIO_UPDATE_W_NS}/fake_id',
                           json=TEST_BIBLIO_UPDATE_JSON)
    assert resp.status_code == UNAUTHORIZED


@pytest.mark.usefixtures('known_caller')
@patch(IS_PERMITTED, autospec=True, return_value=False)
def test_del_bibliography_not_permitted(mock_is_permitted):
    """
    Is a known caller without permission refused with 403 (it used to be
    406)? DELETE sends no JSON body, which must not matter.
    """
    resp = TEST_CLIENT.delete(f'{ep.BIBLIO_DELETE_W_NS}/fake_id',
                              headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == FORBIDDEN
