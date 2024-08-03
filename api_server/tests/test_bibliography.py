from http.client import (
    # FORBIDDEN,
    NOT_FOUND,
    OK,
)

from unittest.mock import patch

from backendcore.security.auth_key import create_auth_key_hdr

import api_server.endpoints as ep

from api_server.apis.bibliography import (
    AUTHORS,
    TITLE,
    KEYWORDS,
)
from common.constants import OBJ_ID_NM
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


def test_bibliography_add_form():
    resp = TEST_CLIENT.get(f'{ep.BIBLIO_ADD_FORM_W_NS}')
    assert resp.status_code == OK


SEC_MANAGER = 'backendcore.security.sec_manager'


@patch(f'{SEC_MANAGER}.is_valid_auth_key',
       autospec=True, return_value=True)
@patch(f'{BIBLIO_QUERY}.delete', autospec=True, return_value=True)
def test_del_bibliography_entry(mock_valid_auth_key, mock_del_entry):
    """
    Can we successfully delete a bibliography entry?
    """
    TEST_JSON = {ep.PASSWORD: 'fake pswd', bqry.OBJ_ID_NM: 'fake ID'}
    resp = TEST_CLIENT.delete(f'{ep.BIBLIO_DELETE_W_NS}/fake%20ID',
                              json=TEST_JSON,
                              headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == OK


@patch(f'{SEC_MANAGER}.is_valid_auth_key',
       autospec=True, return_value=True)
@patch(f'{BIBLIO_QUERY}.delete', autospec=True, return_value=False)
def test_del_bibliography_bad_entry(mock_valid_auth_key, mock_del_entry):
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


@patch(f'{SEC_MANAGER}.is_valid_auth_key',
       autospec=True, return_value=True)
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


TEST_BIBLIO_EDIT_JSON = {ep.PASSWORD: 'Does not matter!',
                         bqry.TITLE: 'Fake title'}


@patch(f'{SEC_MANAGER}.is_valid_auth_key',
       autospec=True, return_value=True)
@patch(f'{BIBLIO_QUERY}.update', autospec=True, return_value=True)
def test_edit_bibliography(mock_valid_auth_key, mock_edit_entry):
    """
    Can we successfull edit an entry?
    """
    resp = TEST_CLIENT.put(f'{ep.BIBLIO_EDIT_W_NS}/fake_id',
                           json=TEST_BIBLIO_EDIT_JSON,
                           headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == OK


@patch(f'{SEC_MANAGER}.is_valid_auth_key',
       autospec=True, return_value=True)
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
