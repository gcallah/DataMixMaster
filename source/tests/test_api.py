# Copyright © 2020 API MixMaster LLC. All rights reserved.

"""
This file contains the tests for api.py.
"""


from source.api import bld_url


def test_bld_url_no_param():
    api = {
        "url": "https://url.com/data"
    }

    bu3 = bld_url(api)
    assert bu3 == "https://url.com/data"


def test_bld_url_single_param():
    """
    Test if bld_url function in api.py is working for a specific api.
    """

    api = {
        "url": "https://url.com/data",
        "params":
        {
            "api_key": "Ojg3NWE2OTRj"
        }
    }

    bu = bld_url(api=api)
    assert bu == "https://url.com/data?&api_key=Ojg3NWE2OTRj"


def test_bld_url_multi_param():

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

    bu2 = bld_url(api=mock_api_2)
    assert bu2 == "https://url.com/data"\
                  "?&method=GetData&DataSetName=GDPbyIndustry"\
                  "&Year=2018&Industry=11"\
                  "&tableID=ALL&Frequency=A,Q&ResultFormat=json"\
                  "&UserID=51FA2546"
