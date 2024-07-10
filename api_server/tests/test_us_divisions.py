from http.client import OK

from unittest.mock import patch

import api_server.endpoints as ep

TEST_CLIENT = ep.app.test_client()


@patch('geo_data.division_form.get_form',
       autospec=True,
       return_value=[])
def test_get_division_form(mock_get_form):
    resp = TEST_CLIENT.get(f'{ep.USDIVISION_FORM_W_NS}')
    assert resp.status_code == OK


def test_get_division_fields():
    resp = TEST_CLIENT.get(f'{ep.USDIVISION_FIELDS_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.USDIVISION_FIELDS], dict)


@patch('geo_data.division_query.fetch_dict',
       return_value={'NEWENG': {'name': 'New England'}})
def test_division_map(mock_fetch_dict):
    resp = TEST_CLIENT.get(f'{ep.USDIVISION_MAP_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.USDIVISIONS], dict)
