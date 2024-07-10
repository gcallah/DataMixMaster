from http.client import OK

from unittest.mock import patch

import api_server.endpoints as ep

TEST_CLIENT = ep.app.test_client()


def test_census_tract_fields():
    resp = TEST_CLIENT.get(f'{ep.CENSUS_TRACT_FIELDS_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.CENSUS_TRACT_FIELDS], dict)


@patch('geo_data.census_tract_form.get_form', autospec=True, return_value=[])
def test_census_tract_form(mock_get_form):
    resp = TEST_CLIENT.get(f'{ep.CENSUS_TRACT_FORM_W_NS}')
    assert resp.status_code == OK


@patch('geo_data.census_tract_query.fetch_by_code',
       autospec=True,
       return_value={'census_tract': '99999', 'state': 'CT'})
def test_retrieve_ctract_by_code(mock_fetch_census_tract):
    resp = TEST_CLIENT.get(f'{ep.CENSUS_TRACT_RETRIEVE_W_NS}/<99999>')
    assert resp.status_code == OK
