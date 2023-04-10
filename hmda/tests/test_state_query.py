from unittest.mock import patch

import hmda.state_query as sq

TEST_STATE = 'CT'


@patch('datasource.data_repos.state_repo.state_exists', return_value=True)
def test_fetch_loans(mock_state_exists):
    assert isinstance(sq.fetch_loans(TEST_STATE), list)


@patch('datasource.data_repos.state_repo.state_exists', return_value=False)
def test_fetch_loans_bad_state(mock_state_exists):
    assert sq.fetch_loans('BAD') is None
