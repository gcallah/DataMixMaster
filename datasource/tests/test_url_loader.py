from requests.models import Response
import json

import pytest

import datasource.url_loader as uldr


A_VALID_URL = 'https://www.gene.com/genieness'
A_BAD_URL = 'qrx7:\\.....'
FAKE_API_INFO = {uldr.FORMAT: uldr.JSON}


def test_init_url_loader():
    """
    Test building a URL loader.
    """
    new_uldr = uldr.UrlLoader(A_VALID_URL)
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
    new_uldr = uldr.UrlLoader(A_VALID_URL)
    json_str = json.dumps(new_uldr.load(FAKE_API_INFO, mock=True))


def test_bld_url_no_param():
    """
    Test that we can build a url with no parameters.
    """
    api = {
        "url": "https://url.com/data"
    }

    url = uldr._bld_url(api)
    assert url == "https://url.com/data"


def test_bld_url_single_param():
    """
    Test that we can build a url with one parameter.
    """
    api = {
        "url": "https://url.com/data",
        "params":
        {
            "api_key": "Ojg3NWE2OTRj"
        }
    }

    url = uldr._bld_url(api)
    assert url == "https://url.com/data?&api_key=Ojg3NWE2OTRj"


def test_bld_url_multi_param():
    """
    Test that we can build a url with more than one paramter.
    Test is dependent on the order of the parameters: must be rewritten.
    """
    mock_api_2 = {
        "url": "https://url.com/data",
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
    url = uldr._bld_url(mock_api_2)
    assert url == "https://url.com/data"\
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
