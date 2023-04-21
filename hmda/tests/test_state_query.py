from unittest.mock import patch

import hmda.state_query as sq

TEST_STATE = 'CT'


STR_INT_KEY = 'An int as str'
STR_KEY = 'Just a string.'


def test_handle_int_params_convert_int():
    new_params = sq.handle_int_params({}, {STR_INT_KEY: '54'})
    assert new_params[STR_INT_KEY] == 54


def test_handle_int_params_dont_convert_str():
    new_params = sq.handle_int_params({}, {STR_KEY: 'Not an int'})
    assert new_params[STR_KEY] == 'Not an int'


@patch('datasource.data_repos.state_repo.state_exists', return_value=True)
def test_fetch_loans(mock_state_exists):
    assert isinstance(sq.fetch_loans(TEST_STATE, 2021), list)


@patch('datasource.data_repos.state_repo.state_exists', return_value=False)
def test_fetch_loans_bad_state(mock_state_exists):
    assert sq.fetch_loans('BAD', 2021) is None
