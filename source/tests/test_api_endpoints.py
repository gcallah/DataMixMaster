from source.api_endpoints import ENDPOINT_STR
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
    assert result.status_code == 404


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
