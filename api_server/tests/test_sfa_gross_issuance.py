from http.client import OK

from unittest.mock import patch

import api_server.endpoints as ep
import api_server.apis as apis


TEST_CLIENT = ep.app.test_client()


def test_template_fields():
    resp = TEST_CLIENT.get(f'{ep.GROSS_ISSUANCE_FIELDS_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[apis.GROSS_ISSUANCE_FIELDS], dict)


def test_template_form():
    resp = TEST_CLIENT.get(f'{ep.GROSS_ISSUANCE_FORM_W_NS}')
    assert resp.status_code == OK


GROSS_ISSUANCE_QUERY = 'sfa.risk_span.gross_issuance.query'


@patch(f'{GROSS_ISSUANCE_QUERY}.fetch_dict',
       return_value={'Mortgage-Backed Security': {'acronym': 'MBS',
                                                  'definition': 'any'}})
def test_template_map(mock_fetch_dict):
    resp = TEST_CLIENT.get(f'{ep.GROSS_ISSUANCE_MAP_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[apis.GROSS_ISSUANCES], dict)
