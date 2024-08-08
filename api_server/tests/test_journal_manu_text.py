from copy import deepcopy

from http.client import (
    FORBIDDEN,
    NOT_ACCEPTABLE,
    NOT_FOUND,
    OK,
)

from unittest.mock import patch

from backendcore.security.auth_key import create_auth_key_hdr

from journal.manuscripts.query import (
    TEST_MANU,
    TITLE,
    STATUS,
)

import api_server.endpoints as ep

from api_server.apis.journal import (
    TEXT,
)

from test_common.patch_locs import (
    SEC_MANAGER,
)

TEST_CLIENT = ep.app.test_client()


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


@patch(f'{SEC_MANAGER}.is_valid_auth_key',
       autospec=True, return_value=True)
@patch(f'{JOURNAL_TEXT_UPDATE}', return_value=True,
       autospec=True)
def test_jtext_update(mock_valid_auth_key, mock_update):
    resp = TEST_CLIENT.put(f'{ep.JTEXT_EDIT_W_NS}/some_title',
                           json=TEST_JTEXT_ENTRY,
                           headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == OK


@patch(f'{SEC_MANAGER}.is_valid_auth_key',
       autospec=True, return_value=True)
def test_jtext_update_missing_text(mock_valid_auth_key):
    resp = TEST_CLIENT.put(f'{ep.JTEXT_EDIT_W_NS}/some_title',
                           json={ep.EDITOR: 'gcallah@mac.com'},
                           headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == NOT_ACCEPTABLE


@patch(f'{SEC_MANAGER}.is_valid_auth_key',
       autospec=True, return_value=True)
def test_jtext_update_missing_editor(mock_valid_auth_key):
    resp = TEST_CLIENT.put(f'{ep.JTEXT_EDIT_W_NS}/some_title',
                           json={TEXT: 'Some text'},
                           headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == FORBIDDEN


@patch(f'{SEC_MANAGER}.is_valid_auth_key',
       autospec=True, return_value=True)
@patch(f'{JOURNAL_TEXT_UPDATE}', side_effect=ValueError,
       autospec=True)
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


@patch(f'{SEC_MANAGER}.is_valid_auth_key', autospec=True, return_value=True)
@patch(f'api_server.apis.journal.is_valid_sub', autospec=True,
       return_value='some text')
@patch(f'{JMANU_QUERY}.add', return_value=True, autospec=True)
def test_jmanu_add_text_entry(mock_valid_auth, mock_valid, mock_add):
    resp = TEST_CLIENT.put(f'{ep.MANU_ADD_W_NS}',
                           data=TEST_MANU,
                           headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == OK


@patch(f'{JMANU_QUERY}.fetch_dict',
       return_value={"Journal manuscript map":
                     {"string": {"code": "string",
                                 "title": "string",
                                 "wcount": "string",
                                 "authors": "string",
                                 "text": "string",
                                 "abstract": "string"
                                }
                     }
                    }
)
def test_jmanu_map(mock_fetch_dict):
    resp = TEST_CLIENT.get(f'{ep.MANU_MAP_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.JOURNAL_MANU_MAP], dict)


JOURNAL_MANU = 'journal.manuscripts'
JOURNAL_MANU_QUERY = f'{JOURNAL_MANU}.query'
JOURNAL_MANU_UPDATE = f'{JOURNAL_MANU_QUERY}.update'
TEST_MANU_ENTRY = {
    TITLE: 'New title',
    STATUS: 'published',
}


@patch(f'{SEC_MANAGER}.is_valid_auth_key',
       autospec=True, return_value=True)
@patch(f'{JOURNAL_MANU_UPDATE}', return_value=True,
       autospec=True)
def test_jmanu_update(mock_valid_auth_key, mock_update):
    resp = TEST_CLIENT.put(f'{ep.MANU_UPDATE_W_NS}/fakeid',
                           json=TEST_MANU_ENTRY,
                           headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == OK


MANU_QUERY = 'journal.manuscripts.query'
TERM = 'term'
SEC_MANAGER = 'backendcore.security.sec_manager'


@patch(f'{SEC_MANAGER}.is_valid_auth_key',
       autospec=True, return_value=True)
@patch(f'{MANU_QUERY}.delete', autospec=True, return_value=True)
def test_jmanu_del(mock_valid_auth_key, mock_del_entry):
    """
    Can we successfully delete a manuscript entry?
    """
    TEST_JSON = {'pwd': 'fake pswd', TERM: 'fake_term'}
    resp = TEST_CLIENT.delete(f'{ep.MANU_DELETE_W_NS}/fake_term',
                              json=TEST_JSON,
                              headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == OK


def test_jmanu_status_map():
    resp = TEST_CLIENT.get(f'{ep.MANU_STATUS_MAP_W_NS}')
    assert isinstance(resp.json[ep.JOURNAL_MANU_STATUS_MAP], dict)


def test_jmanu_fetch_status():
    resp = TEST_CLIENT.get(f'{ep.MANU_FETCH_STATUS_W_NS}/submitted')
    assert isinstance(resp.json, dict)


def test_jmanu_columns_map():
    resp = TEST_CLIENT.get(f'{ep.MANU_COLUMNS_MAP_W_NS}')
    print(ep.MANU_COLUMNS_MAP_W_NS)
    assert isinstance(resp.json[ep.JOURNAL_MANU_COLUMNS_MAP], dict)
