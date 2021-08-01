# Copyright © 2020 API MixMaster LLC. All rights reserved.

from unittest.mock import patch, Mock

import pytest

from source.constants import POST
from exceptions.exceptions import UnknownSubprocessError
from source.req_handler import handle_fetch_req, SUB_PROC_RESP_SEP


@patch('subprocess.run')
def test_unexpected_subprocess_exception(run):
    """
    Tests that the proper exception is thrown when the subprocess fails
    due to an otherwise unhandled cause.
    """

    # mock stdout so we cannot parse the response
    # all subprocess output should be nonzero-length
    run.return_value = Mock(
        stdout='',
        stderr=''
    )
    with pytest.raises(UnknownSubprocessError):
        handle_fetch_req(request=Mock(method=POST, json={}))


@patch('subprocess.run')
def test_bad_http_code(run):
    """
    Tests that the proper exception is thrown when the subprocess fails
    due to an otherwise unhandled cause.
    """
    # mock stdout so we cannot parse the response
    # all subprocess output should be nonzero-length
    run.return_value = Mock(
        stdout=f'hello200{SUB_PROC_RESP_SEP}... other information',
        stderr=''
    )
    with pytest.raises(UnknownSubprocessError):
        handle_fetch_req(request=Mock(method=POST, json={}))
