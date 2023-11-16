"""
This module tests our code for state yearly data queries
"""
from copy import deepcopy

import pytest

import geo_data.state_yearly_query as syqry
from geo_data.state_yearly_query import DATA

TEST_CODE = syqry.TEST_STATE_CODE
TEST_YEAR = syqry.TEST_YEAR


@pytest.fixture(scope='function')
def temp_state_yr():
    """
    Creates an annual state record, then deletes it after test runs.
    """
    new_state = deepcopy(syqry.TEST_STATE_YR)
    syqry.add(new_state)
    yield new_state
    syqry.delete(syqry.TEST_STATE_CODE, syqry.TEST_YEAR)


def test_fetch_list(temp_state_yr):
    states = syqry.fetch_list()
    assert isinstance(states, list)
    assert len(states) > 0


def test_make_key(temp_state_yr):
    assert syqry.make_key(temp_state_yr) == (TEST_CODE, TEST_YEAR)


def test_fetch_dict(temp_state_yr):
    states = syqry.fetch_dict()
    assert(isinstance(states, dict))
    assert syqry.make_key(temp_state_yr) in states


def test_fetch_by_key(temp_state_yr):
    assert syqry.fetch_by_key(TEST_CODE, TEST_YEAR) is not None


def test_fetch_by_state(temp_state_yr):
    assert syqry.fetch_by_state(TEST_CODE) is not None


def test_fetch_by_bad_state(temp_state_yr):
    assert not syqry.fetch_by_state('Bad state')


def test_fetch_by_bad_key(temp_state_yr):
    assert syqry.fetch_by_key('Bad state', TEST_YEAR) is None


def test_create_rpt_rec_debt(temp_state_yr):
    rec = syqry.create_rpt_rec(temp_state_yr, syqry.get_debt_flds(),
                               secur=True)
    for fld in syqry.get_debt_flds():
        assert fld in rec


def test_create_rpt_rec_deliq(temp_state_yr):
    rec = syqry.create_rpt_rec(temp_state_yr, syqry.get_deliq_flds(),
                               secur=True)
    for fld in syqry.get_deliq_flds():
        assert fld in rec


def test_state_deliq_rpt_bad_key(temp_state_yr):
    assert syqry.state_deliq_rpt('Bad state', '1054') is None


def test_state_deliq_rpt(temp_state_yr):
    state_rpt = syqry.state_deliq_rpt(TEST_CODE, TEST_YEAR)
    for fld in syqry.get_deliq_flds():
        assert state_rpt[DATA][fld] == syqry.TEST_STATE_YR[fld]


def test_state_debt_rpt_bad_key(temp_state_yr):
    assert syqry.state_debt_rpt('Bad state', '1054') is None


def test_state_debt_rpt(temp_state_yr):
    state_rpt = syqry.state_debt_rpt(TEST_CODE, TEST_YEAR)
    for fld in syqry.get_debt_flds():
        assert state_rpt[DATA][fld] == syqry.TEST_STATE_YR[fld]
        assert syqry.DEBT_TO_SECUR_MAP[fld] in state_rpt[DATA]


def test_state_balance_rpt_bad_key(temp_state_yr):
    assert syqry.state_balance_rpt('Bad state', '1054') is None


def test_state_balance_rpt(temp_state_yr):
    state_rpt = syqry.state_balance_rpt(TEST_CODE, TEST_YEAR)
    for fld in syqry.get_balance_flds():
        assert isinstance(state_rpt[DATA][fld], int)


def test_state_res_balance_rpt_bad_key(temp_state_yr):
    assert syqry.state_res_balance_rpt('Bad state', '1054') is None


def test_state_res_balance_rpt(temp_state_yr):
    state_rpt = syqry.state_res_balance_rpt(TEST_CODE, TEST_YEAR)
    for fld in syqry.get_res_balance_flds():
        assert isinstance(state_rpt[DATA][fld], int)


def test_state_multi_balance_rpt_bad_key(temp_state_yr):
    assert syqry.state_multi_balance_rpt('Bad state', '1054') is None


def test_state_multi_balance_rpt(temp_state_yr):
    state_rpt = syqry.state_multi_balance_rpt(TEST_CODE, TEST_YEAR)
    for fld in syqry.get_multi_balance_flds():
        assert isinstance(state_rpt[DATA][fld], int)


def test_state_yearly_debt_rpt_bad_state(temp_state_yr):
    state_rpt = syqry.state_yearly_debt_rpt('Bad state')
    assert state_rpt is None


def test_state_yearly_debt_rpt(temp_state_yr):
    state_rpt = syqry.state_yearly_debt_rpt(TEST_CODE)
    assert state_rpt is not None
    for year in state_rpt:
        for fld in syqry.get_debt_flds():
            assert fld in state_rpt[year]


def test_state_yearly_deliq_rpt_bad_state(temp_state_yr):
    state_rpt = syqry.state_yearly_deliq_rpt('Bad state')
    assert state_rpt is None


def test_state_yearly_deliq_rpt(temp_state_yr):
    state_rpt = syqry.state_yearly_deliq_rpt(TEST_CODE)
    assert state_rpt is not None
    for year in state_rpt:
        for fld in syqry.get_deliq_flds():
            assert fld in state_rpt[year]
