from requests.models import Response
import json

import pytest

from datasource.data_source import API_KEY_FLD
import datasource.url_loader as uldr


A_BAD_URL = 'qrx7:\\.....'
FAKE_API_INFO = {uldr.FORMAT: uldr.JSON}
TEST_URL = "https://url.com/data"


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


def test_load():
    """
    json.dumps() will throw an exception if return is bad json.
    """
    new_uldr = uldr.UrlLoader(TEST_URL)
    json_str = json.dumps(new_uldr.load(FAKE_API_INFO, mock=True))


def test_bld_url_no_param():
    """
    Test that we can build a url with no parameters.
    """
    api = {
        "url": TEST_URL
    }
    url = uldr.build_full_url(api)
    assert url == TEST_URL


def test_bld_url_single_param():
    """
    Test that we can build a url with one parameter.
    """
    api = {
        "url": TEST_URL,
        "params":
        {
            "api_key": "Ojg3NWE2OTRj"
        }
    }
    url = uldr.build_full_url(api)
    assert url == f"{TEST_URL}?&api_key=Ojg3NWE2OTRj"


def test_bld_url_w_exclude():
    """
    Test that we can build a url with one parameter.
    """
    api = {
        "url": TEST_URL,
        "params":
        {
            "api_key": "Ojg3NWE2OTRj"
        }
    }
    url = uldr.build_full_url(api, exclude=API_KEY_FLD)
    assert url == f"{TEST_URL}"


def test_bld_url_multi_param():
    """
    Test that we can build a url with more than one paramter.
    Test is dependent on the order of the parameters: must be rewritten.
    """
    mock_api_2 = {
        "url": TEST_URL,
        "params":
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
    url = uldr.build_full_url(mock_api_2)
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
