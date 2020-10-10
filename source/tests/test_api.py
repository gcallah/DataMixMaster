"""
This file contains the tests for api.py.
"""


from unittest import TestCase
from source.api import bld_url


class TestAPI(TestCase):

    def test_bld_url_no_param(self):
        api = {
            "url": "https://url.com/data"
        }

        bu3 = bld_url(api)
        self.assertEqual(bu3, "https://url.com/data")

    def test_bld_url_single_param(self):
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
        self.assertEqual(bu, "https://url.com/data?&api_key=Ojg3NWE2OTRj")

    def test_bld_url_multi_param(self):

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
        self.assertEqual(bu2, "https://url.com/data"
                              "?&method=GetData&DataSetName=GDPbyIndustry"
                              "&Year=2018&Industry=11"
                              "&tableID=ALL&Frequency=A,Q&ResultFormat=json"
                              "&UserID=51FA2546")
