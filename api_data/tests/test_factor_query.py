"""
This module tests our code for managing API factors.
"""
import pytest

import api_data.factor_query as fqry

TEST_CODE = 'test_fact'
TEST_NAME = 'Test factor'
GARBAGE_FACT = 'Factor code that will never be used.'

TEST_FACT_REC = {
    fqry.CODE: TEST_CODE,
    fqry.NAME: TEST_NAME,
}


def del_test_fact():
    try:
        # Just in case it was leftover:
        fqry.delete(TEST_CODE)
    except Exception:
        pass


@pytest.fixture(scope='function')
def temp_fact():
    """
    Category fixture. Creates a factor, then deletes it after test runs.
    """
    del_test_fact()
    fqry.add(TEST_CODE, TEST_NAME)
    yield
    fqry.delete(TEST_CODE)


@pytest.fixture(scope='function')
def new_fact():
    """
    Category fixture. Creates a factor, but does NOT delete it.
    """
    del_test_fact()
    fqry.add(TEST_CODE, TEST_NAME)


def test_fetch_list(temp_fact):
    factors = fqry.fetch_list()
    assert(isinstance(factors, list))
    assert(len(factors) > 0)


def test_fetch_dict(temp_fact):
    factors = fqry.fetch_dict()
    assert(isinstance(factors, dict))
    assert(len(factors) > 0)
    for code in factors:
        assert isinstance(factors[code], dict)


def test_fetch_by_code(temp_fact):
    assert fqry.fetch_by_code(TEST_CODE) == TEST_FACT_REC


def test_delete(new_fact):
    assert fqry.delete(TEST_CODE) is not None
    assert not fqry.exists(TEST_CODE)


def test_delete_doesnt_exist():
    with pytest.raises(ValueError):
        assert fqry.delete(GARBAGE_FACT)


def test_create_dup_fact(temp_fact):
    with pytest.raises(ValueError):
        fqry.add(TEST_CODE, TEST_NAME)


def test_fact_exists(temp_fact):
    """
    Test whether we can tell that a factor exists or not.
    """
    assert fqry.exists(TEST_CODE)
    assert not fqry.exists(GARBAGE_FACT)
