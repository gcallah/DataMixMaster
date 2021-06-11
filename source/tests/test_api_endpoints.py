# Copyright © 2020 API MixMaster LLC. All rights reserved.

"""
This file contains the tests for our app's endpoints.
"""
from http.client import OK, NOT_FOUND, FORBIDDEN, BAD_REQUEST

from data.db_builder import remove_user
from source.api import get_api
from source.api_endpoints import ENDPOINT_STR
from source.client import (
    TYPE, MENU, TITLE, DEF, CHOICES, URL, METHOD, TEXT,
    DEF_CHOICE, MAIN_MENU
)
from source.data_set import FOOTNOTES
from source.constants import (
    NAME, DESCR, DTYPE, STYPE, API_RESP_HDRS, OUR_HDRS,
    COLS, DATA, COL_TYPE, API_IDS
)
from user_auth.signup import API_TOKEN, EMAIL, PASSWORD, FIRST_NAME, LAST_NAME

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
    result = client.get(f'/fetch_data?{API_IDS}={NON_EXISTENT_API}')
    assert result.status_code == NOT_FOUND


def test_call_inactive_api(client):
    """
    We should refuse to call apis marked as inactive in our DB.
    """
    result = client.get(f'/fetch_data?{API_IDS}=2')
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
    resp = client.get(f'/fetch_data?{API_IDS}=0')
    resp_json = resp.get_json()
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
    resp = client.get(f'/fetch_data?{API_IDS}=15')
    resp_json = resp.json
    assert resp_json[NAME] == api[NAME]


def test_change_api_ds_title(client):
    """
    Check if client can change the DataSet's title.
    """
    new_title = "new_title"
    resp = client.get(f'/fetch_data?{API_IDS}=0&title={new_title}')
    resp_json = resp.get_json()
    assert resp_json[NAME] == new_title


def test_fetch_get_api_ids(client):
    """
    Test that we can fetch from a single api from GET /fetch_data
    """
    resp = client.get(f'/fetch_data?{API_IDS}=0')
    assert resp.status_code == OK


def test_simple_join_get_w_yaml(client):
    """
    Test that we can request a simple join of two endpoints via GET with
    a yaml join spec file provided.
    """
    resp = client.get(f'/fetch_data?{API_IDS}=15,16&spec=simple.yaml')
    assert resp.status_code == OK


def test_simple_join_get_no_yaml(client):
    """
    Test that we can request a simple join of two endpoints via GET with
    no yaml join spec file provided.
    """
    resp = client.get(f'/fetch_data?{API_IDS}=15,16')
    assert resp.status_code == OK


def test_change_joined_ds_title(client):
    """
    Check if required fields are returned for an API.
    """
    new_title = "new_title"
    resp = client.get(f'/fetch_data?{API_IDS}=15,16&title={new_title}')
    resp_json = resp.get_json()
    assert resp_json[NAME] == new_title


def test_csv_fetch(client):
    resp = client.get(f'/fetch_data?{API_IDS}=15&fmt=csv')
    assert resp.status_code == OK


def test_html_fetch(client):
    resp = client.get(f'/fetch_data?{API_IDS}=15&fmt=html')
    assert resp.status_code == OK


def test_menubar(client):
    resp = client.get('/menubar')
    assert resp.json[TYPE] == MENU
    assert resp.json[TITLE] == MAIN_MENU
    assert resp.json[DEF] == DEF_CHOICE
    first_choice = resp.json[CHOICES]["0"]
    assert URL in first_choice
    assert METHOD in first_choice
    assert TEXT in first_choice
    assert DESCR in first_choice


def test_404(client):
    """
    Tests that we properly return a 404 status code if a url we don't support
    was called.
    """
    resp = client.get('/aCrazyURLWeWouldNeverUseForOurSite')
    assert resp.status_code == NOT_FOUND


def test_signup(client):
    """
    Tests correct signup.
    """
    email = 'hello@world.com'
    pw = 'pw'
    resp = client.post('/signup',
                       json={
                           EMAIL: email,
                           PASSWORD: pw,
                           FIRST_NAME: 'hello',
                           LAST_NAME: 'world',
                       })
    assert resp.status_code == OK
    assert resp.json[API_TOKEN] is not None
    # todo: do we really need to import from the user auth logic? look into
    # running a cleanup method after every test.
    remove_user(email, pw)


def test_bad_signup(client):
    """
    Tests that signup fails without required field (in this case email).
    """
    email = 'hello@world.com'
    pw = 'pw'
    resp = client.post('/signup',
                       json={
                           PASSWORD: pw,
                           FIRST_NAME: 'hello',
                           LAST_NAME: 'world',
                       })
    assert resp.status_code == BAD_REQUEST
    # todo: do we really need to import from the user auth logic? look into
    # running a cleanup method after every test.
    remove_user(email, pw)
