from http.client import OK

from unittest.mock import patch

import api_server.endpoints as ep

TEST_CLIENT = ep.app.test_client()


def test_get_can_region_fields():
    resp = TEST_CLIENT.get(f'{ep.CAN_REGION_FIELDS_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.CAN_REGION_FIELDS], dict)


@patch('geo_data.can_region_form.get_form', return_value=[])
def test_get_can_region_form(mock_get_form):
    resp = TEST_CLIENT.get(f'{ep.CAN_REGION_FORM_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.CAN_REGION_FORM], list)


@patch('geo_data.can_region_query.fetch_dict',
       return_value={'QUE': {'code': 'QUE', 'name': 'Quebec'}})
def test_can_region_map(mock_fetch_dict):
    resp = TEST_CLIENT.get(f'{ep.CAN_REGION_MAP_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.CAN_REGIONS], dict)
