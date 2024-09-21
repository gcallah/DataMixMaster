from http.client import (
    FORBIDDEN,
    NOT_FOUND,
    OK,
)

from unittest.mock import patch

from backendcore.security.auth_key import create_auth_key_hdr

import api_server.endpoints as ep
import api_server.apis as apis


TEST_CLIENT = ep.app.test_client()


def test_crt_index_fields():
    resp = TEST_CLIENT.get(f'{ep.CRT_INDICES_FIELDS_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[apis.CRT_INDICES_FIELDS], dict)


def test_crt_index_form():
    resp = TEST_CLIENT.get(f'{ep.CRT_INDICES_FORM_W_NS}')
    assert resp.status_code == OK


CRT_INDICES_QUERY = 'sfa.fontinilla.query'


@patch(f'{CRT_INDICES_QUERY}.fetch_dict',
       return_value={ep.CRT_INDICES: {'date': '2024-01-01',
                                      'index': 'any'}})
def test_crt_index_map(mock_fetch_dict):
    resp = TEST_CLIENT.get(f'{ep.CRT_INDICES_MAP_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[apis.CRT_INDICES], dict)
