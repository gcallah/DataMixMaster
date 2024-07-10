from http.client import OK

from unittest.mock import patch

from api_server.consts import (
    AMIS,
    AMI_FIELDS,
)
import api_server.endpoints as ep

TEST_CLIENT = ep.app.test_client()


@patch('geo_data.ami_form.get_form', return_value=[])
def test_get_ami_form(mock_get_form):
    resp = TEST_CLIENT.get(f'{ep.AMI_FORM_W_NS}')
    assert resp.status_code == OK


def test_get_ami_fields():
    resp = TEST_CLIENT.get(f'{ep.AMI_FIELDS_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[AMI_FIELDS], dict)


@patch('geo_data.ami_query.fetch_list', return_value=[])
def test_get_ami_list(mock_fetch_amis):
    resp = TEST_CLIENT.get(f'{ep.AMI_LIST_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[AMIS], list)
