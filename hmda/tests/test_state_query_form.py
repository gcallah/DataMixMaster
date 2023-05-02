from unittest.mock import patch

import hmda.fields_descr as flds
import hmda.state_query_form as sqf


def test_get_form():
    assert isinstance(sqf.get_form(), list)


def test_get_form_descr():
    assert isinstance(sqf.get_form_descr(), dict)


def test_get_fld_names():
    ret = sqf.get_fld_names()
    assert isinstance(ret, list)
    assert flds.STATE in ret


@patch('datasource.data_repos.state_repo.fetch_states',
       return_value={'CT': 'Connecticut', 'NY': 'New York'})
def test_get_states(mock_fetch_states):
    ret = sqf.get_states()
    assert isinstance(ret, dict)
    assert 'NY' in ret
