# Copyright © 2020 API MixMaster LLC. All rights reserved.

"""
This file contains the tests for api.py.
"""
from propargs.propargs import PropArgs

from source.api import _bld_url, PARAMS, URL, VAR_PARAMS


def test_bld_url_no_param():
    """
    Test that we can build a url with no parameters.
    """

    api = {
        "url": "https://url.com/data"
    }

    url = _bld_url(api)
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

    url = _bld_url(api=api)
    assert url == "https://url.com/data?&api_key=Ojg3NWE2OTRj"


def test_bld_url_multi_param():
    """
    Test that we can build a url with more than one paramter.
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

    url = _bld_url(api=mock_api_2)
    assert url == "https://url.com/data"\
                  "?&method=GetData&DataSetName=GDPbyIndustry"\
                  "&Year=2018&Industry=11"\
                  "&tableID=ALL&Frequency=A,Q&ResultFormat=json"\
                  "&UserID=51FA2546"


def test_bld_url_variable_param():
    """
    Test that we can build a url with variable parameters.
    """

    mock_api_2 = {
        URL: 'https://url.com/data',
        PARAMS:
            {
                'api_key': 'Ojg3NWE2OTRj'
            },
        VAR_PARAMS:
            {
                'user_id': '909710901097'
            }
    }

    # initialize global props
    PropArgs("test pa", prop_dict={'user_id': {'val': 'abcdefg'}})

    url = _bld_url(api=mock_api_2)

    assert url == "https://url.com/data"\
                  "?&api_key=Ojg3NWE2OTRj"\
                  "&user_id=abcdefg"
