from unittest.mock import patch

import hmda.flds_interface as fldsi
import hmda.state_query as sq

TEST_STATE = 'CT'


STR_INT_KEY = 'An int as str'
STR_KEY = 'Just a string.'


def test_try_convert_param_int():
    assert sq.try_convert_param('45') == 45


def test_try_convert_param_str():
    assert sq.try_convert_param('George') == 'George'


def test_handle_int_params_convert_int():
    new_params = sq.handle_int_params({}, {STR_INT_KEY: '54'})
    assert new_params[STR_INT_KEY] == 54


def test_handle_int_params_dont_convert_str():
    new_params = sq.handle_int_params({}, {STR_KEY: 'Not an int'})
    assert new_params[STR_KEY] == 'Not an int'


def test_handle_special_params():
    col_hdr = fldsi.get_col_hdr(fldsi.RACE, fldsi.TEST_RACE)
    new_params = sq.handle_special_params({},
                                          {sq.COL_HDR_PARAM: col_hdr})
    assert new_params[fldsi.RACE] == fldsi.TEST_RACE


@patch('datasource.data_repos.state_repo.state_exists', return_value=True)
def test_fetch_loans(mock_state_exists):
    assert isinstance(sq.fetch_loans(TEST_STATE, 2021), list)


@patch('datasource.data_repos.state_repo.state_exists', return_value=False)
def test_fetch_loans_bad_state(mock_state_exists):
    assert sq.fetch_loans('BAD', 2021) is None
