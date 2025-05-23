from http.client import (
    NOT_FOUND,
    OK,
)

import pytest
from unittest.mock import patch
from functools import wraps


from test_common.patch_locs import CAT_EXISTS

API_PKG = 'api_data'
API_QUERY = f'{API_PKG}.api_query'

from api_server.apis.api_data import NUM_RESULTS
import api_server.endpoints as ep
from api_server.tests.test_endpoints import KOUKOU_API

TEST_CLIENT = ep.app.test_client()
GET_DATA_SOURCE_DATA = f'{API_QUERY}.get_data_source_data'
GET_DATA_SOURCE_URL = f'{API_QUERY}.get_data_source_url'
FETCH_DICT = f'{API_QUERY}.fetch_short_dict'
FETCH_BY_KEY = f'{API_QUERY}.fetch_by_key'
FETCH_LIST = f'{API_PKG}.utils.api_summary'


@patch(CAT_EXISTS, return_value=True, autospec=True)
@patch(FETCH_DICT, return_value={'any dict': 'will do'}, autospec=True)
def test_apis_summary(mock_fetch_dict, mock_cat_exists):
    """
    Test returning an API dict.
    """
    resp = TEST_CLIENT.get(f'{ep.API_DATA}?{NUM_RESULTS}=10')
    resp_json = resp.get_json()
    assert isinstance(resp_json, dict)
    assert len(resp_json) > 0  # should have at least 1 ds!


@pytest.mark.skip('This test still too slow.')
@patch(FETCH_LIST, return_value=['any list', 'will do'], autospec=True)
def test_apis_summary_list(mock_fetch_list):
    """
    Test returning an API list.
    """
    resp = TEST_CLIENT.get(f'{ep.API_DATA}/{ep.LIST}')
    resp_json = resp.get_json()
    assert isinstance(resp_json[ep.API_PRE], list)
    assert len(resp_json) > 0  # should have at least 1 ds!


@patch(GET_DATA_SOURCE_DATA, return_value=None, autospec=True)
def test_get_api_data_bad_api(mock_get_data_source_data):
    """
    Test that we get the right error back fetching a 'bad' data source.
    """
    resp = TEST_CLIENT.get(f'{ep.API_DATA}/{ep.DATA}/BadAPI')
    assert resp.status_code == NOT_FOUND


@patch(GET_DATA_SOURCE_URL, return_value='https://whoisearl.com', autospec=True)
@patch(GET_DATA_SOURCE_DATA, return_value='Some data', autospec=True)
def test_get_api_data(mock_data, mock_url):
    """
    Test that we can fetch the "raw" data from a data source.
    """
    resp = TEST_CLIENT.get(f'{ep.API_DATA}/{ep.DATA}/{KOUKOU_API}')
    assert resp.status_code == OK


@patch(FETCH_BY_KEY, return_value={'Some json': {'fld': 1}}, autospec=True)
def test_get_api_info(mock_fetch_by_key):
    """
    Test that we can fetch the info about a data source.
    """
    resp = TEST_CLIENT.get(f'{ep.API_DATA}/{KOUKOU_API}')
    assert resp.status_code == OK


@patch(FETCH_BY_KEY, return_value=None, autospec=True)
def test_get_api_info_no_such_api(mock_fetch_by_key):
    """
    Test that we can fetch the info about a data source.
    """
    resp = TEST_CLIENT.get(f'{ep.API_DATA}/NoSuchAPI')
    assert resp.status_code == NOT_FOUND
