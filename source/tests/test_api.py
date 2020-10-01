from unittest import TestCase

from source.api import bld_url


class TestApi(TestCase):

    def test_bld_url_with_no_param(self):
        mock_api_3 = {
            "url": "https://api.bls.gov/publicAPI/v1/timeseries/data/"
        }

        bu3 = bld_url(api=mock_api_3)
        self.assertEqual(bu3, "https://api.bls.gov/publicAPI/v1/timeseries/data/")

    def test_bld_url_with_single_param(self):
        '''
        Test if bld_url function in api.py is working for a specific api.
        '''

        mock_api_1 = {
            "url": "https://api-v2.intrinio.com/companies/IBM/historical_data/close_price",
            "params":
            {
                "api_key": "Ojg3NWE2OTRjNDI3YzQ5MmM3NzE5MDVjMzE1ZTJjODhj"
            }
        }

        bu = bld_url(api=mock_api_1)
        self.assertEqual(bu, "https://api-v2.intrinio.com/companies/IBM/historical_data/close_price"
                             "?&api_key=Ojg3NWE2OTRjNDI3YzQ5MmM3NzE5MDVjMzE1ZTJjODhj")

    def test_bld_url_with_multi_param(self):

        mock_api_2 = {
            "url": "http://apps.bea.gov/api/data/",
            "params":
                {
                    "method": "GetData",
                    "DataSetName": "GDPbyIndustry",
                    "Year": "2018",
                    "Industry": "11",
                    "tableID": "ALL",
                    "Frequency": "A,Q",
                    "ResultFormat": "json",
                    "UserID": "51FA2546-BCC2-4B07-B4FC-1891150AD02D"
                }
        }

        bu2 = bld_url(api=mock_api_2)
        self.assertEqual(bu2, "http://apps.bea.gov/api/data/"
                              "?&method=GetData&DataSetName=GDPbyIndustry&Year=2018"
                              "&Industry=11&tableID=ALL&Frequency=A,Q&ResultFormat=json"
                              "&UserID=51FA2546-BCC2-4B07-B4FC-1891150AD02D")