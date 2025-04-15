from unittest.mock import patch

from http.client import (
    FORBIDDEN,
    OK,
)

import api_server.endpoints as ep
from api_server.apis.infra import (EMAIL, PASS_PHRASE)

TEST_CLIENT = ep.app.test_client()

IS_AUTHORIZED_PATCH = 'api_server.apis.infra.is_authorized'

TEST_QUERY_STRING = {
   EMAIL: 'test',
   PASS_PHRASE: 'test',
}


@patch(IS_AUTHORIZED_PATCH, return_value=True, autospec=True)
def test_server_log(mock_authorization):
    resp = TEST_CLIENT.get(ep.SERVERS_SERVER_LOG_W_NS,
                           query_string=TEST_QUERY_STRING)
    assert resp.status_code == OK


@patch(IS_AUTHORIZED_PATCH, return_value=False, autospec=True)
def test_server_log_unauthorized(mock_authorization):
    resp = TEST_CLIENT.get(ep.SERVERS_SERVER_LOG_W_NS,
                           query_string=TEST_QUERY_STRING)
    assert resp.status_code == FORBIDDEN


@patch(IS_AUTHORIZED_PATCH, return_value=True, autospec=True)
def test_error_log(mock_authorization):
    resp = TEST_CLIENT.get(ep.SERVERS_ERROR_LOG_W_NS,
                           query_string=TEST_QUERY_STRING)
    assert resp.status_code == OK


@patch(IS_AUTHORIZED_PATCH, return_value=False, autospec=True)
def test_error_log_unauthorized(mock_authorization):
    resp = TEST_CLIENT.get(ep.SERVERS_ERROR_LOG_W_NS,
                           query_string=TEST_QUERY_STRING)
    assert resp.status_code == FORBIDDEN


@patch(IS_AUTHORIZED_PATCH, return_value=True, autospec=True)
def test_access_log(mock_authorization):
    resp = TEST_CLIENT.get(ep.SERVERS_ACCESS_LOG_W_NS,
                           query_string=TEST_QUERY_STRING)
    assert resp.status_code == OK


@patch(IS_AUTHORIZED_PATCH, return_value=False, autospec=True)
def test_access_log_unauthorized(mock_authorization):
    resp = TEST_CLIENT.get(ep.SERVERS_ACCESS_LOG_W_NS,
                           query_string=TEST_QUERY_STRING)
    assert resp.status_code == FORBIDDEN


@patch(IS_AUTHORIZED_PATCH, return_value=True, autospec=True)
def test_server_map(mock_authorization):
    resp = TEST_CLIENT.get(ep.SERVERS_MAP_W_NS,
                           query_string=TEST_QUERY_STRING)
    assert resp.status_code == OK


@patch(IS_AUTHORIZED_PATCH, return_value=False, autospec=True)
def test_server_map_unauthorized(mock_authorization):
    resp = TEST_CLIENT.get(ep.SERVERS_MAP_W_NS,
                           query_string=TEST_QUERY_STRING)
    assert resp.status_code == FORBIDDEN
