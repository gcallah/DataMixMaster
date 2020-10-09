from flask_restx import Resource
from source.api_endpoints import ENDPOINT_STR, API
from source.data_set import NAME, DESCR, DTYPE, STYPE, API_RESP_HDRS, \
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
    assert result.status_code == 200


def test_api_not_found(client):
    """
    Check if user selected API that doesn't exist raises a 404 Error.
    """
    result = client.get('/API/9876543210')
    assert result.status_code == 404


def test_fields():
    """
    Check if required fields exist for a given API.
    """
    api_endpoint = API(Resource)
    result = api_endpoint.get(0)

    assert NAME in result[0]
    assert DESCR in result[0]
    assert DTYPE in result[0]
    assert STYPE in result[0]
    assert OUR_HDRS in result[0]
    assert API_RESP_HDRS in result[0]
    assert COL_NAMES in result[0]
    assert DATA in result[0]
