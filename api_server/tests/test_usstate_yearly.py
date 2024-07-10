from http.client import OK

from unittest.mock import patch

import api_server.endpoints as ep

from geo_data.state_yearly_query import (
    TEST_STATE_CODE,
    TEST_STATE_YR,
    TEST_YEAR,
)

TEST_CLIENT = ep.app.test_client()


def test_state_yearly_fields():
    resp = TEST_CLIENT.get(f'{ep.USSTATE_YR_FLDS_W_NS}')
    assert resp.status_code == OK
    assert isinstance(resp.json[ep.USSTATE_YR_FIELDS], dict)


@patch('geo_data.state_yearly_query.fetch_by_key',
       return_value=TEST_STATE_YR,
       autospec=True)
def test_state_balance_rpt(mock_fetch_by_key):
    resp = TEST_CLIENT.get(f'{ep.USSTATE_YR_BALANCE_RPT_W_NS}/'
                           f'{TEST_STATE_CODE}/{TEST_YEAR}')
    assert resp.status_code == OK
    assert isinstance(resp.json, dict)


@patch('geo_data.state_yearly_query.fetch_by_key',
       return_value=TEST_STATE_YR,
       autospec=True)
def test_state_debt_rpt(mock_fetch_by_key):
    resp = TEST_CLIENT.get(f'{ep.USSTATE_YR_DEBT_RPT_W_NS}/'
                           f'{TEST_STATE_CODE}/{TEST_YEAR}')
    assert resp.status_code == OK
    assert isinstance(resp.json, dict)


@patch('geo_data.state_yearly_query.state_yearly_debt_rpt',
       return_value=TEST_STATE_YR,
       autospec=True)
def test_state_yearly_debt_rpt(mock_fetch_yearly_debt_rpt):
    resp = TEST_CLIENT.get(f'{ep.USSTATE_YR_YRLY_DEBT_RPT_W_NS}/'
                           f'{TEST_STATE_CODE}')
    assert resp.status_code == OK
    assert isinstance(resp.json, dict)


@patch('geo_data.state_yearly_query.fetch_by_key',
       return_value=TEST_STATE_YR,
       autospec=True)
def test_state_deliq_rpt(mock_fetch_by_key):
    resp = TEST_CLIENT.get(f'{ep.USSTATE_YR_DELIQ_RPT_W_NS}'
                           f'/{TEST_STATE_CODE}/{TEST_YEAR}')
    # print(f'{ep.USSTATE_YR_DELIQ_RPT_W_NS}/{TEST_STATE_CODE}/{TEST_YEAR}')
    assert resp.status_code == OK
    assert isinstance(resp.json, dict)


@patch('geo_data.state_yearly_query.state_yearly_deliq_rpt',
       return_value=TEST_STATE_YR,
       autospec=True)
def test_state_yearly_deliq_rpt(mock_fetch_by_key):
    resp = TEST_CLIENT.get(f'{ep.USSTATE_YR_YRLY_DELIQ_RPT_W_NS}/'
                           f'{TEST_STATE_CODE}')
    assert resp.status_code == OK
    assert isinstance(resp.json, dict)
