# Copyright © 2020 API MixMaster LLC. All rights reserved.

"""
This file contains the tests for our app's endpoints.
"""
import http.client as http_client
from http.client import OK, NOT_FOUND, FORBIDDEN
import sys
import html5lib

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
    resp = client.get(f'{endp.ENDPOINTS}/{endp.LIST}')
    resp_json = resp.get_json()
    print(f'{resp_json=}')
    print(f'{endp.VALID_ENDPOINTS=}')
    for ep in endp.VALID_ENDPOINTS:
        print(f'{ep=}')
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
    result = client.get(f'{endp.FETCH_W_NS}?{API_IDS}={NON_EXISTENT_API}')
    assert result.status_code == NOT_FOUND


def test_change_api_ds_title(client, api):
    """
    Check if client can change the DataSet's title.
    """
    new_title = "new_title"
    resp = client.get(
        f'{endp.FETCH_W_NS}?{API_IDS}={apis.TEST_API_ID}&title={new_title}'
    )
    resp_json = resp.get_json()
    assert resp_json[ds.NAME] == new_title


def test_fetch_get_api_ids(client, api):
    """
    Test that we can fetch from a single api from GET /fetch_data
    """
    resp = client.get(f'{endp.FETCH_W_NS}?{API_IDS}={apis.TEST_API_ID}')
    assert resp.status_code == OK


def test_csv_fetch(client, api):
    resp = client.get(f'{endp.FETCH_W_NS}?{API_IDS}={apis.TEST_API_ID}&fmt=csv')
    assert resp.status_code == OK
    # TODO: assert the response is parsable as csv


def test_html_fetch(client, api):
    resp = client.get(f'{endp.FETCH_W_NS}?{API_IDS}={apis.TEST_API_ID}&fmt=html')
    assert resp.status_code == OK
    parser = html5lib.HTMLParser(strict=True)
    # The parser will raise an exception for bad HTML, no need for assertion.
    parser.parse(resp.get_data())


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
