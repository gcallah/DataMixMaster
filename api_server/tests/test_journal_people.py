import sys

from copy import deepcopy
from http.client import (
    FORBIDDEN,
    NOT_ACCEPTABLE,
    NOT_FOUND,
    OK,
)

from unittest.mock import patch
import pytest

from backendcore.security.auth_key import create_auth_key_hdr

import journal.journal_api.journal

import journal.people.query as pqry

import api_server.endpoints as ep
import api_server.apis as apis


TEST_CLIENT = ep.app.test_client()


def get_person():
    return deepcopy(pqry.TEST_PERSON)


def test_people_fields():
    print(f'{ep.PEOPLE_FIELDS_W_NS=}')
    resp = TEST_CLIENT.get(f'{ep.PEOPLE_FIELDS_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[apis.PEOPLE_FIELDS], dict)


def test_people_form():
    resp = TEST_CLIENT.get(f'{ep.PEOPLE_FORM_W_NS}')
    assert resp.status_code == OK


def test_people_create_form():
    resp = TEST_CLIENT.get(f'{ep.PEOPLE_CREATE_FORM_W_NS}')
    assert resp.status_code == OK


PEOPLE_QUERY = 'journal.people.query'
TERM = 'term'
SEC_MANAGER = 'backendcore.security.sec_manager'


@patch(f'{SEC_MANAGER}.is_valid_auth_key',
       autospec=True, return_value=True)
@patch(f'{PEOPLE_QUERY}.delete', autospec=True, return_value=True)
def test_people_del(mock_valid_auth_key, mock_del_entry):
    """
    Can we successfully delete a people entry?
    """
    TEST_JSON = {'pwd': 'fake pswd', TERM: 'fake_term'}
    resp = TEST_CLIENT.delete(f'{ep.PEOPLE_DELETE_W_NS}/fake_term',
                              json=TEST_JSON,
                              headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == OK


@patch(f'{SEC_MANAGER}.is_valid_auth_key',
       autospec=True, return_value=True)
@patch(f'{PEOPLE_QUERY}.delete', autospec=True, side_effect=ValueError)
def test_people_del_bad_entry(mock_valid_auth_key, mock_del_entry):
    """
    Does trying to delete a non existant people entry return a not found
    error?
    """
    TEST_JSON = {ep.PASSWORD: 'fake pswd', TERM: 'fake term'}
    resp = TEST_CLIENT.delete(f'{ep.PEOPLE_DELETE_W_NS}', json=TEST_JSON,
                              headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == NOT_FOUND


@patch(f'{SEC_MANAGER}.is_valid_auth_key',
       autospec=True, return_value=False)
def test_people_add_bad_auth(mock_valid_auth_key):
    """
    """
    resp = TEST_CLIENT.put(f'{ep.PEOPLE_CREATE_W_NS}',
                           json=get_person(),
                           headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == FORBIDDEN


TEST_ID = '66b5042ce29e935df9c3fd13'  # Nothing special about it


@patch(f'{PEOPLE_QUERY}.fetch_dict',
       return_value={'any id will do': get_person()})
def test_people_read(mock_fetch_dict):
    resp = TEST_CLIENT.get(f'{ep.PEOPLE_READ_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[apis.PEOPLE], dict)


@patch(f'{PEOPLE_QUERY}.fetch_dict',
       return_value={'any id will do': get_person()})
def test_people_masthead(mock_fetch_dict):
    resp = TEST_CLIENT.get(f'{ep.PEOPLE_MASTHEAD_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[apis.MASTHEAD], dict)


@patch(f'{SEC_MANAGER}.is_valid_auth_key',
       autospec=True, return_value=True)
@patch(f'{PEOPLE_QUERY}.update', autospec=True, return_value=True)
def test_people_update(mock_valid_auth_key, mock_update_entry):
    """
    Can we successfull update an entry?
    """
    TEST_JSON = {ep.PASSWORD: 'Does not matter!', 'fld1': 'New def'}
    resp = TEST_CLIENT.put(f'{ep.PEOPLE_UPDATE_W_NS}/term', json=TEST_JSON,
                           headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == OK


@patch(f'{SEC_MANAGER}.is_valid_auth_key',
       autospec=True, return_value=True)
@patch(f'{PEOPLE_QUERY}.update', autospec=True, return_value=False)
def test_people_update_no_match(mock_valid_auth_key, mock_update_entry):
    """
    Does trying to update a non existant people entry return a not found
    error?
    """
    TEST_JSON = {ep.PASSWORD: 'Does not matter!', 'fld1': 'New def'}
    resp = TEST_CLIENT.put(f'{ep.PEOPLE_UPDATE_W_NS}/FAKE_TERM',
                           json=TEST_JSON,
                           headers=create_auth_key_hdr('fake auth'))
    assert resp.status_code == NOT_FOUND
