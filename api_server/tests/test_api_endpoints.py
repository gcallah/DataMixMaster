# Copyright © 2020 API MixMaster LLC. All rights reserved.

"""
This file contains the tests for our app's endpoints.
"""
import http.client as http_client
from http.client import OK, NOT_FOUND, FORBIDDEN
import sys

import pytest

import data.cats as cats
import data.apis as apis
import dataset.data_set as ds
from common.params import API_IDS
import api_server.api_endpoints as endp
from api_server.client import (
    TYPE, MENU, TITLE, DEF, CHOICES, URL, METHOD, TEXT,
    DEF_CHOICE, MAIN_MENU
)

NON_EXISTENT_API = -1


@pytest.fixture(scope='function')
def api():
    """
    Creates an active API for the tests. Deletes it after the test is finished.
    """
    apis.create_test_api()
    yield
    apis.del_api(apis.TEST_API_ID)


def test_hello(client):
    """
    See if Hello works.
    """
    resp_json = client.get(endp.HELLO).get_json()
    assert isinstance(resp_json['message'], str)


def test_endpoints(client):
    """
    Test that we can call the "endpoints" endpoint.
    """
    resp = client.get(endp.ENDPOINTS)
    resp_json = resp.get_json()
    for ep in endp.VALID_ENDPOINTS:
        assert ep in resp_json[endp.ENDPOINT_STR]


def test_apis_list(client, api):
    """
    We should give the client only active APIs.
    """
    resp = client.get(endp.APIS)
    resp_json = resp.get_json()
    assert len(resp_json) > 0
    for api in resp_json.values():
        assert api['active']


def test_api_not_found(client):
    """
    Check if user selected API that doesn't exist raises a 404 Error.
    """
    result = client.get(f'{endp.FETCH_DATA}?{API_IDS}={NON_EXISTENT_API}')
    assert result.status_code == NOT_FOUND


@pytest.mark.skip("Need to either mock API or create one for this test.")
def test_call_inactive_api(client):
    """
    We should refuse to call apis marked as inactive in our DB.
    """
    result = client.get(f'{endp.FETCH_DATA}?{API_IDS}=2')
    assert result.status_code == FORBIDDEN


def test_api_fields(client, api):
    """
    Check if required fields are returned for an API.
    No way these required fields should simply be hard-coded in a test!
    """
    col_fields = [ds.NAME, ds.COL_TYPE, ds.FOOTNOTES]
    resp = client.get(f'{endp.FETCH_DATA}?{API_IDS}={apis.TEST_API_ID}')
    print(f'In test_api_fields {resp=}')
    resp_json = resp.get_json()
    print('Past resp.get_json()')
    for field in endp.REQ_API_FLDS:
        print('looping through endp req fields')
        assert field in resp_json
    for col_json in resp_json[ds.COLS]:
        for field in col_fields:
            assert field in col_json


@pytest.mark.skip("This test must NOT rely on get_api().")
def test_default_title(client, api):
    """
    Test that if no title is explicitly given, we default the DataSet's name
    to the API's name.
    """
    api = get_api(apis.TEST_API_ID)
    resp = client.get(f'{endp.FETCH_DATA}?{API_IDS}={apis.TEST_API_ID}')
    resp_json = resp.json
    assert resp_json[ds.NAME] == api[ds.NAME]


def test_change_api_ds_title(client, api):
    """
    Check if client can change the DataSet's title.
    """
    new_title = "new_title"
    resp = client.get(
        f'{endp.FETCH_DATA}?{API_IDS}={apis.TEST_API_ID}&title={new_title}'
    )
    resp_json = resp.get_json()
    assert resp_json[ds.NAME] == new_title


def test_fetch_get_api_ids(client, api):
    """
    Test that we can fetch from a single api from GET /fetch_data
    """
    resp = client.get(f'{endp.FETCH_DATA}?{API_IDS}={apis.TEST_API_ID}')
    assert resp.status_code == OK


@pytest.mark.skip("Need to either mock or create two APIs for this test.")
def test_simple_join_get_w_yaml(client):
    """
    Test that we can request a simple join of two endpoints via GET with
    a yaml join spec file provided.
    """
    resp = client.get(f'{endp.FETCH_DATA}?{API_IDS}=15,16&spec=simple.yaml')
    assert resp.status_code == OK


@pytest.mark.skip("Need to either mock or create two APIs for this test.")
def test_simple_join_get_no_yaml(client):
    """
    Test that we can request a simple join of two endpoints via GET with
    no yaml join spec file provided.
    """
    resp = client.get(f'{endp.FETCH_DATA}?{API_IDS}=15,16')
    assert resp.status_code == OK


@pytest.mark.skip("Need to either mock API or create one for this test.")
def test_change_joined_ds_title(client):
    """
    Check if required fields are returned for an API.
    """
    new_title = "new_title"
    resp = client.get(f'{endp.FETCH_DATA}?{API_IDS}=15,16&title={new_title}')
    resp_json = resp.get_json()
    assert resp_json[ds.NAME] == new_title


def test_csv_fetch(client, api):
    resp = client.get(f'{endp.FETCH_DATA}?{API_IDS}={apis.TEST_API_ID}&fmt=csv')
    assert resp.status_code == OK
    # TODO: assert the response is parsable as csv


def test_html_fetch(client, api):
    resp = client.get(f'{endp.FETCH_DATA}?{API_IDS}={apis.TEST_API_ID}&fmt=html')
    assert resp.status_code == OK
    # TODO: assert the response is parsable as html


@pytest.mark.skip(
    "Skip until we figure out how to best mock cats now that"
    " we're storing them outside our code."
)
def test_get_cats(client):
    """
    Our categories have to be a dictionary.
    And there had better be more than one of them!
    """
    cats = client.get(endp.CATS)
    assert isinstance(cats.json, dict)
    assert len(cats.json) > 1


@pytest.mark.skip("Should create an api to test on.")
def test_get_apis_by_cat(client):
    """
    Should return the APIs for just one category.
    """
    resp = client.get(f'{endp.APIS}?{endp.CAT}={cats.A_KNOWN_CAT_CODE}')
    api_dict = resp.get_json()
    print(api_dict, file=sys.stderr)
    for api_id in api_dict:
        # TODO: the key to check is apis.CAT_CODE, not endp.CAT
        assert api_dict[api_id][endp.CAT] == cats.A_KNOWN_CAT_CODE


def test_get_apis_by_subset(client, api):
    """
    Test that we can fetch APIs that belong to a subset.

    TODO: This test should create a second api whose category does
    not belong to the given subset.
    """
    resp = client.get(f'{endp.APIS}?{endp.SUBSET}={apis.TEST_SUBSET}')
    api_dict = resp.get_json()
    assert len(api_dict) > 0
    for api_id in api_dict:
        assert api_dict[api_id][apis.SUBSET][apis.TEST_SUBSET] == 1


@pytest.mark.skip("Need to figure out how to setup test DB for this.")
def test_get_api_summary(client):
    """
    Test that the API summary works.
    """
    resp = client.get(f'{endp.APISUM}')
    print(resp)
    api_list = resp.get_json()
    print(api_list)
    assert len(api_list) > 0


def test_menubar(client):
    resp = client.get('/menubar')
    assert resp.json[TYPE] == MENU
    assert resp.json[TITLE] == MAIN_MENU
    assert resp.json[DEF] == DEF_CHOICE
    first_choice = resp.json[CHOICES]["0"]
    assert URL in first_choice
    assert METHOD in first_choice
    assert TEXT in first_choice
    assert ds.DESCR in first_choice


def test_404(client):
    """
    Tests that we properly return a 404 status code if a url we don't support
    was called.
    """
    resp = client.get('/aCrazyURLWeWouldNeverUseForOurSite')
    assert resp.status_code == NOT_FOUND


@pytest.mark.skip("Need to mock out testing stripe calls.")
def test_create_checkout_session(client):
    resp = client.post(endp.CHECKOUT_SESSION)
    assert resp.status_code == http_client.SEE_OTHER
