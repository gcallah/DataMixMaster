"""
Tests log.py
"""
import common.log as log

TEST_STR = "Hello!"


def test_error():
    assert log.ERROR in log.log_error(TEST_STR)
    assert TEST_STR in log.log_error(TEST_STR)


def test_warn():
    assert log.WARN in log.log_warn(TEST_STR)
    assert TEST_STR in log.log_warn(TEST_STR)


def test_info():
    assert log.INFO in log.log_info(TEST_STR)
    assert TEST_STR in log.log_info(TEST_STR)
