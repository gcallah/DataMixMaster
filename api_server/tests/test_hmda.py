from http.client import (
    NOT_FOUND,
    OK,
)

from unittest.mock import patch

import api_server.endpoints as ep

from api_server.apis.hmda_data import (
    HMDA_FIELDS,
    MORT_AGGRS,
    MORTGAGES,
)
from api_server.consts import (
    ACCESS_TOKEN,
    HMDA_ACCESS_TOKEN,
)

from hmda.state_query import TEST_LOANS
from hmda.aggr_query import TEST_AGGRS


TEST_CLIENT = ep.app.test_client()
QUERY_STATE_EXISTS = 'geo_data.state_query.state_exists'


def add_access_token():
    return f"{ACCESS_TOKEN}={HMDA_ACCESS_TOKEN}"


def test_get_hmda_field_list():
    resp = TEST_CLIENT.get(f'{ep.HMDA_FIELDS_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[HMDA_FIELDS], dict)


@patch('hmda.aggr_form.get_form', return_value=[])
def test_get_hmda_aggr_form(mock_get_form):
    resp = TEST_CLIENT.get(f'{ep.HMDA_AGGR_FORM_W_NS}')
    assert resp.status_code == OK


@patch('hmda.aggr_query.fetch_aggr_data', return_value=TEST_AGGRS)
def test_get_hmda_aggr_map(mock_fetch_aggrs):
    url = f'{ep.HMDA_AGGR_MAP_W_NS}?fields=loan_amount'
    url += '&states=AK&'
    url += add_access_token()
    resp = TEST_CLIENT.get(url)
    assert resp.status_code == OK
    assert isinstance(resp.json[MORT_AGGRS], list)


@patch('hmda.state_query_form.get_form', return_value=[])
def test_get_hmda_state_form(mock_get_form):
    resp = TEST_CLIENT.get(f'{ep.HMDA_STATE_FORM_W_NS}')
    assert resp.status_code == OK


@patch('hmda.state_query.fetch_loans', return_value=TEST_LOANS)
@patch(QUERY_STATE_EXISTS, return_value=True)
def test_get_hmda_state_list(mock_fetch_loans, mock_state_exists):
    url = f'{ep.HMDA_STATE_LIST_W_NS}/CT/2021?'
    url += add_access_token()
    resp = TEST_CLIENT.get(url)
    assert resp.status_code == OK
    assert isinstance(resp.json[MORTGAGES], list)


@patch(QUERY_STATE_EXISTS, return_value=False)
def test_get_hmda_state_list_bad_state(mock_state_exists):
    url = f'{ep.HMDA_STATE_LIST_W_NS}/ZZ/2021?'
    url += add_access_token()
    resp = TEST_CLIENT.get(url)
    assert resp.status_code == NOT_FOUND
