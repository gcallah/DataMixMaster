"""
Shared fixtures for the API server tests.
"""
from unittest.mock import patch

import pytest

from test_common.patch_locs import FETCH_ID_BY_AUTH_KEY

TEST_CALLER = 'caller@example.com'


@pytest.fixture
def known_caller():
    """
    Make any auth key belong to TEST_CALLER, so protected routes get past
    the 401 check and on to the permission check.
    """
    with patch(FETCH_ID_BY_AUTH_KEY, autospec=True, return_value=TEST_CALLER):
        yield TEST_CALLER
