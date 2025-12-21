"""
This module tests our code for state queries
"""
from copy import deepcopy

import pytest

import geo_data.state_query as sqry


@pytest.fixture(scope='function')
def temp_state():
    """
    Creates a state, then deletes it after test runs.
    """
    new_state = deepcopy(sqry.TEST_STATE)
    sqry.add(new_state)
    yield
    sqry.delete(sqry.TEST_STATE_CODE)


def test_get_code_from_nm(temp_state):
    assert sqry.get_code_from_nm(sqry.TEST_STATE_NM) == sqry.TEST_STATE_CODE


def test_get_choices_by_fips(temp_state):
    choices = sqry.get_choices_by_fips()
    assert isinstance(choices, dict)
    assert sqry.TEST_FIPS in choices


def test_get_state_code_by_fips(temp_state):
    code = sqry.get_state_code_by_fips(sqry.TEST_FIPS)
    assert code == sqry.TEST_STATE_CODE


def test_get_state_code_by_bad_fips(temp_state):
    code = sqry.get_state_code_by_fips('Not a valid FIPS!')
    assert code is None


def test_get_fips(temp_state):
    fips = sqry.get_fips()
    assert isinstance(fips, list)
    assert len(fips) > 0


def test_get_state_nm(temp_state):
    assert sqry.get_state_nm(sqry.TEST_STATE_CODE) == sqry.TEST_STATE_NM


def test_get_state_nm_bad_code(temp_state):
    assert sqry.get_state_nm('A bogus state code') is None


def test_state_exists(temp_state):
    assert sqry.state_exists(sqry.TEST_STATE_CODE)


def test_state_not_exists(temp_state):
    assert not sqry.state_exists('A bogus state code')


def test_fetch_by_code(temp_state):
    """
    Can't test with simple equality of the two dicts, cause
    we drop a field in fetch_by_code().
    """
    state = sqry.fetch_by_code(sqry.TEST_STATE_CODE)
    for fld in state:
        assert state[fld] == sqry.TEST_STATE[fld]


def test_fetch_by_code_not_there(temp_state):
    assert sqry.fetch_by_code('A bogus state code') is None


def test_fetch_list(temp_state):
    states = sqry.fetch_list()
    assert isinstance(states, list)
    assert (len(states) > 0)


def test_fetch_dict(temp_state):
    states = sqry.fetch_dict()
    assert isinstance(states, dict)
    assert (len(states) > 0)


def test_fetch_codes(temp_state):
    states = sqry.fetch_codes()
    assert isinstance(states, list)
    assert len(states) > 0


def test_fetch_codes_incorrect_div(temp_state):
    states = sqry.fetch_codes(div='incorrect')
    assert len(states) == 0


def test_fetch_codes_correct_div(temp_state):
    states = sqry.fetch_codes(div=sqry.TEST_DIV)
    assert len(states) > 0
