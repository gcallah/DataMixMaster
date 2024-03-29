"""
This module tests our code for managing API sec_types.
"""
import pytest

import sfa.securities.sec_type_query as sqry

TEST_CODE = 'test_sec_type'
TEST_NAME = 'Test sec_type'
GARBAGE_SEC_TYPE = 'Factor code that will never be used.'

TEST_SEC_TYPE_REC = {
    sqry.CODE: TEST_CODE,
    sqry.NAME: TEST_NAME,
}


def del_test_sec_type():
    try:
        # Just in case it was leftover:
        sqry.delete(TEST_CODE)
    except Exception:
        pass


@pytest.fixture(scope='function')
def temp_sec_type():
    """
    Category fixture. Creates a sec_type, then deletes it after test runs.
    """
    del_test_sec_type()
    sqry.add(TEST_CODE, TEST_NAME)
    yield
    sqry.delete(TEST_CODE)


@pytest.fixture(scope='function')
def new_sec_type():
    """
    Category fixture. Creates a sec_type, but does NOT delete it.
    """
    del_test_sec_type()
    sqry.add(TEST_CODE, TEST_NAME)


def test_fetch_list(temp_sec_type):
    sec_types = sqry.fetch_list()
    assert(isinstance(sec_types, list))
    assert(len(sec_types) > 0)


def test_fetch_dict(temp_sec_type):
    sec_types = sqry.fetch_dict()
    assert(isinstance(sec_types, dict))
    assert(len(sec_types) > 0)
    for code in sec_types:
        assert isinstance(sec_types[code], dict)


def test_fetch_by_code(temp_sec_type):
    assert sqry.fetch_by_code(TEST_CODE) == TEST_SEC_TYPE_REC


def test_delete(new_sec_type):
    assert sqry.delete(TEST_CODE) is not None
    assert not sqry.exists(TEST_CODE)


def test_delete_doesnt_exist():
    with pytest.raises(ValueError):
        assert sqry.delete(GARBAGE_SEC_TYPE)


def test_create_dup_sec_type(temp_sec_type):
    with pytest.raises(ValueError):
        sqry.add(TEST_CODE, TEST_NAME)


def test_sec_type_exists(temp_sec_type):
    """
    Test whether we can tell that a sec_type exists or not.
    """
    assert sqry.exists(TEST_CODE)
    assert not sqry.exists(GARBAGE_SEC_TYPE)
