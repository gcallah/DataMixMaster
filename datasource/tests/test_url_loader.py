from requests.models import Response
import json

import pytest
from unittest.mock import patch

from common.api_consts import API_KEY_FLD
import datasource.url_loader as uldr
from datasource.data_source import (get_test_data_source, PARAMS, URL)


TEST_URL = "https://url.com/data"
A_BAD_URL = 'qrx7:\\.....'
FAKE_API_INFO = {uldr.FORMAT: uldr.JSON}
API_KEY = "api_key"
TEST_KEY = "Ojg3NWE2OTRj"

def test_init_url_loader():
    """
    Test building a URL loader.
    """
    new_uldr = uldr.UrlLoader(TEST_URL)
    assert isinstance(new_uldr, uldr.UrlLoader)


def test_bad_init_url_loader():
    """
    Test failing to build a URL loader.
    """
    with pytest.raises(ValueError):
        new_uldr = uldr.UrlLoader(A_BAD_URL)


def test_make_data_req():
    ret = uldr.make_data_req(FAKE_API_INFO, mock=True)
    assert isinstance(ret, Response)

@patch('api_data.cat_query.exists', return_value=True)
def test_load(cat_mock):
    """
    json.dumps() will throw an exception if return is bad json.
    """
    new_uldr = uldr.UrlLoader(TEST_URL)
    json_str = json.dumps(new_uldr.load(get_test_data_source(), mock=True))


@patch('api_data.cat_query.exists', return_value=True)
def test_bld_url_no_param(cat_mock):
    """
    Test that we can build a url with no parameters.
    """
    update = {
        URL: TEST_URL
    }
    url = uldr.build_full_url(get_test_data_source(update=update, omit=[PARAMS]))
    assert url == TEST_URL


@patch('api_data.cat_query.exists', return_value=True)
def test_bld_url_single_param(cat_mock):
    """
    Test that we can build a url with one parameter.
    """
    update = {
        URL: TEST_URL,
        PARAMS:
        {
            API_KEY: TEST_KEY
        }
    }
    datasource = get_test_data_source(update=update)
    url = uldr.build_full_url(datasource)
    assert url == f"{TEST_URL}?&{API_KEY}={TEST_KEY}"


@patch('api_data.cat_query.exists', return_value=True)
def test_bld_url_w_exclude(cat_mock):
    """
    Test that we can build a url with one parameter.
    """
    update = {
        URL: TEST_URL,
        PARAMS:
        {
            API_KEY: TEST_KEY
        }
    }
    datasource = get_test_data_source(update=update)
    url = uldr.build_full_url(datasource, exclude=API_KEY_FLD)
    assert url == f"{TEST_URL}"


@patch('api_data.cat_query.exists', return_value=True)
def test_bld_url_multi_param(cat_mock):
    """
    Test that we can build a url with more than one paramter.
    Test is dependent on the order of the parameters: must be rewritten.
    """
    mock_update = {
        URL: TEST_URL,
        PARAMS:
            {
                "method": "GetData",
                "DataSetName": "GDPbyIndustry",
                "Year": "2018",
                "Industry": "11",
                "tableID": "ALL",
                "Frequency": "A,Q",
                "ResultFormat": "json",
                "UserID": "51FA2546"
            }
    }
    datasource = get_test_data_source(update=mock_update)
    url = uldr.build_full_url(datasource)
    assert url == f"{TEST_URL}"\
                  "?&method=GetData&DataSetName=GDPbyIndustry"\
                  "&Year=2018&Industry=11"\
                  "&tableID=ALL&Frequency=A,Q&ResultFormat=json"\
                  "&UserID=51FA2546"


def test_bld_url_variable_param():
    """
    Test that we can build a url with variable parameters.
    Test must be rewritten.
    """
    assert True


@patch('api_data.cat_query.exists', return_value=True)
def test_get_footnotes_url_get(cat_mock):
    """
    Test that the get footnotes url properly calls build_full_url if a get type
    datasource is passed in.
    """
    mock_update = {
        URL: TEST_URL,
        uldr.METHOD: uldr.GET,
        uldr.PARAMS:
            {
                "testParam":"stuff"
            }
    }
    datasource = get_test_data_source(update=mock_update)
    url = uldr.get_footnotes_url(datasource)
    assert url == f'{TEST_URL}?&testParam=stuff'


@patch('api_data.cat_query.exists', return_value=True)
def test_get_footnotes_url_post(cat_mock):
    """
    Test that the get footnotes url properly returns none if a post type
    datasource is passed in.
    """
    mock_update = {
        URL: TEST_URL,
        uldr.METHOD: uldr.POST,
        uldr.PARAMS:
            {
                "testParam":"stuff"
            }
    }
    datasource = get_test_data_source(update=mock_update)
    url = uldr.get_footnotes_url(datasource)
    assert url == None
