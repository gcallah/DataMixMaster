"""
Tests log.py
"""
from unittest.mock import call, patch

from common.log import _chunk_print

TEST_MSG = "0123456789987654321001234"


@patch('common.log._get_max_len')
@patch('builtins.print')
def test_chunk_print(mock_print, mock_get_max_len):
    """
    Test chunk printing for a given log length.
    """
    mock_get_max_len.return_value = 10
    _chunk_print(TEST_MSG)
    mock_print.assert_has_calls([call(TEST_MSG[0:10]),
                                call(TEST_MSG[10:20]),
                                call(TEST_MSG[20:25])])


@patch('common.log._get_max_len')
@patch('builtins.print')
def test_chunk_print_no_log_len(mock_print, mock_get_max_len):
    """
    Test that we print all at once if no log length is given in the env.
    """
    mock_get_max_len.return_value = 0
    _chunk_print(TEST_MSG)
    mock_print.assert_has_calls([call(TEST_MSG)])
