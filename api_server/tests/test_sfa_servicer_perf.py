from http.client import OK

from unittest.mock import patch

import api_server.endpoints as ep
import api_server.apis as apis


TEST_CLIENT = ep.app.test_client()


def test_template_fields():
    resp = TEST_CLIENT.get(f'{ep.SERVICER_PERF_FIELDS_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[apis.SERVICER_PERF_FIELDS], dict)


def test_template_form():
    resp = TEST_CLIENT.get(f'{ep.SERVICER_PERF_FORM_W_NS}')
    assert resp.status_code == OK


SERVICER_PERF_QUERY = 'sfa.risk_span.servicer_perf.query'


@patch(f'{SERVICER_PERF_QUERY}.fetch_dict',
       return_value={'Mortgage-Backed Security': {'acronym': 'MBS',
                                                  'definition': 'any'}})
def test_template_map(mock_fetch_dict):
    resp = TEST_CLIENT.get(f'{ep.SERVICER_PERF_MAP_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[apis.SERVICER_PERFS], dict)
