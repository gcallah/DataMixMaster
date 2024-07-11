from http.client import (
    NOT_FOUND,
    OK,
)

from unittest.mock import patch

import api_server.endpoints as ep

TEST_CLIENT = ep.app.test_client()


@patch('geo_data.county_query.fetch_by_code',
       autospec=True,
       return_value={'fips': '99999', 'state': 'CT'})
def test_retrieve_county_by_fips(mock_fetch_county):
    resp = TEST_CLIENT.get(f'{ep.USCNT_RETRIEVE_W_NS}/<99999>')
    assert resp.status_code == OK


@patch('geo_data.county_query.fetch_by_code',
       autospec=True,
       return_value=None)
def test_retrieve_county_by_bad_fips(mock_fetch_county):
    resp = TEST_CLIENT.get(f'{ep.USCNT_RETRIEVE_W_NS}/<fake_fips>')
    assert resp.status_code == NOT_FOUND
