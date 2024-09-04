from http.client import (
    NOT_FOUND,
    OK,
)

from unittest.mock import patch

import api_server.endpoints as ep

TEST_CLIENT = ep.app.test_client()
FETCH_BY_CODE = 'geo_data.state_query.fetch_by_code'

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


@patch(FETCH_BY_CODE, 
       return_value={'code': 'CT', 'name': 'Connecticut'})
def test_retrieve_state_by_code(mock_fetch_state):
    resp = TEST_CLIENT.get(f'{ep.USSTATE_RETRIEVE_W_NS}/<CT>')
    assert resp.status_code == OK


@patch(FETCH_BY_CODE,
       return_value=None)
def test_retrieve_state_by_bad_code(mock_fetch_state):
    resp = TEST_CLIENT.get(f'{ep.USSTATE_RETRIEVE_W_NS}/<JR>')
    assert resp.status_code == NOT_FOUND
