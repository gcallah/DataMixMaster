from unittest.mock import patch

from http.client import (
    OK,
)

from backendcore.security.auth_key import create_auth_key_hdr

import api_data.api_query as aqry

from test_common.patch_locs import (
    CAT_EXISTS,
)

import api_server.endpoints as ep
import api_server.apis.add_api as aa


TEST_CLIENT = ep.app.test_client()


def test_list_api_form_list():
    resp = TEST_CLIENT.get(ep.ADD_API_FORM_LIST_W_NS)
    resp_json = resp.get_json()
    assert isinstance(resp_json, dict)
    assert len(resp_json) > 0  # should have at least 1 ds!


def test_list_api_form():
    resp = TEST_CLIENT.get(f'{ep.ADD_API_FORM_W_NS}/{aa.TEST_SOURCE}')
    resp_json = resp.get_json()
    assert isinstance(resp_json, dict)
    assert len(resp_json) > 0  # should have at least 1 ds!


SEC_MANAGER2 = 'backendcore.security.sec_manager2'

TEST_API_DATA = {
    "user": "kristian.d.nikolov@gmail.com",
    "pass_phrase": "Crucial Decision",
    "name": "US: 10-Year Treasury Constant Maturity",
    "cat_code": "MACRO",
    "stype": "1M",
    "domain": "percentage",
    "units": " Percent, Not Seasonally Adjusted ",
    "series_id": "T10Y2Y",
    "cite": "St. Louis Federal Reserve Economic Data",
    "country": "USA"}


@patch(f'{SEC_MANAGER2}.is_permitted', return_value=True, autospec=True)
@patch(CAT_EXISTS, return_value=True, autospec=True)
@patch('geo_data.country_query.exists', return_value=True, autospec=True)
def test_add_api(mock_country_exists, mock_exists, mock_is_permitted):
    # Monkey patch:
    aqry.APICollection.__init__ = aqry.APICollection.test_init
    aqry.empty_cache()
    resp = TEST_CLIENT.put(f'{ep.ADD_API_W_NS}/FRED',
                           headers=create_auth_key_hdr('some key'),
                           json=TEST_API_DATA)
    assert resp.status_code == OK
