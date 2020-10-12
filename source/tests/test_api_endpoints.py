"""
This file contains the tests for our app's endpoints.
"""

from http.client import OK, NOT_FOUND, FORBIDDEN
from source.api_endpoints import ENDPOINT_STR
from source.constants import NAME, DESCR, DTYPE, STYPE, API_RESP_HDRS, \
    OUR_HDRS, COL_NAMES, DATA


def test_hello(client):
    """
    See if Hello works.
    """
    resp_json = client.get('/hello').get_json()
    assert resp_json['message'] == "Hello, World!"


def test_endpoints(client):
    """
    Test that we can call the "endpoints" endpoint.
    """
    resp = client.get('/endpoints')
    resp_json = resp.get_json()
    endpoints = ['/', '/API/<int:api_id>', '/APIs', '/Home', '/endpoints',
                 '/hello', '/simplejoin', '/static/<path:filename>',
                 '/swagger.json', '/swaggerui/<path:filename>']

    assert resp_json[ENDPOINT_STR] == endpoints


def test_home(client):
    """
    Check that home returns an html page.
    """
    result = client.get('/Home')
    assert result.status_code == OK


def test_apis_list(client):
    """
    We should give the client only active APIs.
    """
    resp = client.get('/APIs')
    resp_json = resp.get_json()

    for api in resp_json.values():
        assert api['active']


def test_api_not_found(client):
    """
    Check if user selected API that doesn't exist raises a 404 Error.
    """
    result = client.get('/API/9876543210')
    assert result.status_code == NOT_FOUND


def test_call_inactive_api(client):
    """
    We should refuse to call apis marked as inactive in our DB.
    """
    result = client.get('/API/1')
    assert result.status_code == FORBIDDEN


def test_api_fields(client):
    """
    Check if required fields are returned for an API.
    """
    fields = [NAME, DESCR, DTYPE,
              STYPE, OUR_HDRS, API_RESP_HDRS,
              COL_NAMES, DATA]

    resp = client.get('/API/0')
    resp_json = resp.get_json()

    for field in fields:
        assert field in resp_json


def test_api_join(client):
    """
    Test that we can request a join of two endpoints.
    """
    resp = client.get('/simplejoin?api1_id=15&api2_id=16')

    assert resp.status_code == OK
