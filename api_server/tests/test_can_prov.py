from http.client import OK

from unittest.mock import patch

import api_server.endpoints as ep

TEST_CLIENT = ep.app.test_client()


def test_get_can_prov_fields():
    resp = TEST_CLIENT.get(f'{ep.CAN_PROV_FIELDS_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.CAN_PROV_FIELDS], dict)


@patch('geo_data.can_prov_form.get_form', return_value=[])
def test_get_can_prov_form(mock_get_form):
    resp = TEST_CLIENT.get(f'{ep.CAN_PROV_FORM_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.CAN_PROV_FORM], list)


@patch('geo_data.can_prov_query.fetch_dict',
       return_value={'QC': {'name': 'Quebec'}})
def test_can_prov_map(mock_fetch_dict):
    resp = TEST_CLIENT.get(f'{ep.CAN_PROV_MAP_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.CAN_PROVS], dict)
