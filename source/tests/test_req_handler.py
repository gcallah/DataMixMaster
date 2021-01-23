# Copyright © 2020 API MixMaster LLC. All rights reserved.

from unittest.mock import patch, Mock

import pytest

from source.constants import POST
from exceptions.exceptions import UnknownSubprocessException
from source.req_handler import handle_fetch_req


@patch('subprocess.run')
def test_unexpected_subprocess_exception(run):
    """
    Tests that the proper exception is thrown when the subprocess fails
    due to an otherwise unhandled cause.
    """

    # mock stdout so we cannot parse the response
    # all subprocess output should be nonzero-length
    run.stdout = ''
    with pytest.raises(UnknownSubprocessException):
        handle_fetch_req(request=Mock(method=POST, json={}))
