from http.client import OK

from unittest.mock import patch

import api_server.endpoints as ep

TEST_CLIENT = ep.app.test_client()


def test_get_region_fields():
    resp = TEST_CLIENT.get(f'{ep.USREGION_FIELDS_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.USREGION_FIELDS], dict)


@patch('geo_data.region_form.get_form', return_value=[])
def test_get_region_form(mock_get_form):
    resp = TEST_CLIENT.get(f'{ep.USREGION_FORM_W_NS}')
    assert resp.status_code == OK


@patch('geo_data.region_query.fetch_dict',
       return_value={'NE': {'name': 'Northeast'}})
def test_region_map(mock_fetch_dict):
    resp = TEST_CLIENT.get(f'{ep.USREGION_MAP_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.USREGIONS], dict)
