# Copyright © 2020 API MixMaster LLC. All rights reserved.

"""
This file contains the tests for our app's endpoints.
"""
import os

import yaml
from http.client import OK, NOT_FOUND, FORBIDDEN

from source.api import get_api, TEST_REQ
from source.api_endpoints import ENDPOINT_STR
from source.data_set import FOOTNOTES
from source.common import NAME, DESCR, DTYPE, STYPE, API_RESP_HDRS, OUR_HDRS, \
    COLS, DATA, COL_TYPE

NON_EXISTENT_API = -1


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
    endpoints = ['/APIs', '/Home', '/endpoints', '/hello', '/fetch_data']

    for ep in endpoints:
        assert ep in resp_json[ENDPOINT_STR]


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
    result = client.get(f'/fetch_data?api_ids={NON_EXISTENT_API}')
    assert result.status_code == NOT_FOUND


def test_call_inactive_api(client):
    """
    We should refuse to call apis marked as inactive in our DB.
    """
    result = client.get('/fetch_data?api_ids=2')
    assert result.status_code == FORBIDDEN


def test_api_fields(client):
    """
    Check if required fields are returned for an API.
    """
    fields = [NAME, DESCR, DTYPE,
              STYPE, OUR_HDRS, API_RESP_HDRS,
              COLS, DATA]

    col_fields = [
        NAME, COL_TYPE, FOOTNOTES
    ]

    # set up mock response for api request
    os.environ[TEST_REQ] = "True"
    resp = client.get('/fetch_data?api_ids=0')
    resp_json = resp.get_json()

    # set up mock response for api request
    os.environ[TEST_REQ] = "False"

    for field in fields:
        assert field in resp_json

    for col_json in resp_json[COLS]:
        for field in col_fields:
            assert field in col_json


def test_default_title(client):
    """
    Test that if no title is explicitly given, we default the DataSet's name
    to the API's name.
    """
    api = get_api('15')
    resp = client.get('/fetch_data?api_ids=15')

    resp_json = resp.json

    assert resp_json[NAME] == api[NAME]


def test_change_api_ds_title(client):
    """
    Check if client can change the DataSet's title.
    """
    new_title = "new_title"

    resp = client.get(f'/fetch_data?api_ids=0&title={new_title}')
    resp_json = resp.get_json()

    assert resp_json[NAME] == new_title


def test_fetch_get_api_id(client):
    """
    Test that we can fetch from a single api from GET /fetch_data
    """
    resp = client.get('/fetch_data?api_ids=15')

    assert resp.status_code == OK


def test_simple_join_get_w_yaml(client):
    """
    Test that we can request a simple join of two endpoints via GET with
    a yaml join spec file provided.
    """
    resp = client.get('/fetch_data?api_ids=15,16&spec=simple.yaml')

    assert resp.status_code == OK


def test_simple_join_get_no_yaml(client):
    """
    Test that we can request a simple join of two endpoints via GET with
    no yaml join spec file provided.
    """
    resp = client.get('/fetch_data?api_ids=15,16')

    assert resp.status_code == OK


def test_change_joined_ds_title(client):
    """
    Check if required fields are returned for an API.
    """
    new_title = "new_title"

    resp = client.get(f'/fetch_data?api_ids=15,16&title={new_title}')
    resp_json = resp.get_json()

    assert resp_json[NAME] == new_title


def test_simple_join_post(client):
    """
    Test that we can request a simple join of two endpoints via POST.
    """
    spec = {'APIs': [{'15': None}, {'16': None}]}

    resp = client.post('/fetch_data',
                       json=dict(spec_str=yaml.dump(spec)))

    assert resp.status_code == OK


def test_complex_join_post(client):
    """
    Test that we can perform a join where one of the DataSets is transformed
    into another stype.
    """

    yaml_spec = """
    consts:
      &NO_CHANGE null

    APIs:
      - "0":
          freq: 1YS
          col_specs:
            - cols: [value]
              type: float64
              func: mean
      - "14": *NO_CHANGE
    """

    resp = client.post('/fetch_data', json=dict(spec_str=yaml_spec))

    assert resp.status_code == OK


def test_complex_join_file(client):
    """
    Tests that we can GET /fetch_data for a complex join when only
    a spec file name is provided in the URL.
    """
    resp = client.get(
        '/fetch_data?spec_file_nm=monthly_to_yearly_example.yaml'
    )

    assert resp.status_code == OK


def test_csv_fetch(client):
    resp = client.get('/fetch_data?api_ids=15&fmt=csv')

    assert resp.status_code == OK


def test_html_fetch(client):
    resp = client.get('/fetch_data?api_ids=15&fmt=html')

    assert resp.status_code == OK
