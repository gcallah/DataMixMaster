
"""
Tests for api_common.py.
"""
import pytest

import api_server.api_common as acmn


def test_get_args_from_str():
    args = acmn.get_args_from_str('arg1=val1&arg2=val2')
    assert args['arg1'] == 'val1'
    assert args['arg2'] == 'val2'


def test_bad_args_from_str():
    with pytest.raises(ValueError):
        acmn.get_args_from_str('arg1&arg2')
