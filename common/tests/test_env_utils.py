import os

import common.env_utils as envu
import unittest.mock as mock

TEST_VAR = 'TEST_FLAG_ON_VAR'

@mock.patch.dict(os.environ, {}, clear=True)
def test_flag_not_set():
    """
    Tests if the env var is not set flag_on(..) returns False.
    """
    assert not envu.flag_on(TEST_VAR)


def test_flag_on():
    """
    Tests if the env var is "True", "true", or "1" we return True.
    """
    with mock.patch.dict(
        os.environ,
        {TEST_VAR: 'True'},
        clear=True):
        assert envu.flag_on(TEST_VAR)
    with mock.patch.dict(
        os.environ,
        {TEST_VAR: 'true'},
        clear=True):
        assert envu.flag_on(TEST_VAR)
    with mock.patch.dict(
        os.environ,
        {TEST_VAR: envu.FLAG_ON_BIT},
        clear=True):
        assert envu.flag_on(TEST_VAR)

def test_flag_not_on():
    """
    Tests if the env var is "False", "false", or "0" we return False.
    """
    with mock.patch.dict(
        os.environ,
        {TEST_VAR: 'False'},
        clear=True):
        assert not envu.flag_on(TEST_VAR)
    with mock.patch.dict(
        os.environ,
        {TEST_VAR: 'false'},
        clear=True):
        assert not envu.flag_on(TEST_VAR)
    with mock.patch.dict(
        os.environ,
        {TEST_VAR: envu.FLAG_OFF_BIT},
        clear=True):
        assert not envu.flag_on(TEST_VAR)
