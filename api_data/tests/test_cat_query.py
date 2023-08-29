"""
This module tests our code for managing API categories.
"""
import pytest

import api_data.cat_query as cqry

TEST_CAT_CODE = 'test_cat'
TEST_CAT_NM = 'Test Cat'
GARBAGE_CAT = 'Cat code that will never be used.'
TEST_CAT_REC = {
    cqry.CAT_CODE: TEST_CAT_CODE,
    cqry.CAT_NM: TEST_CAT_NM,
}


def del_test_cat():
    try:
        # Just in case it was lestover:
        cqry.delete(TEST_CAT_CODE)
    except Exception:
        pass


@pytest.fixture(scope='function')
def temp_cat():
    """
    Category fixture. Creates a category, then deletes it after test runs.
    """
    del_test_cat()
    cqry.add(TEST_CAT_CODE, TEST_CAT_NM)
    yield
    cqry.delete(TEST_CAT_CODE)


@pytest.fixture(scope='function')
def new_cat():
    """
    Category fixture. Creates a category, but does NOT delete it.
    """
    del_test_cat()
    cqry.add(TEST_CAT_CODE, TEST_CAT_NM)


def test_fetch_list(temp_cat):
    categories = cqry.fetch_list()
    assert(isinstance(categories, list))
    assert(len(categories) > 0)


def test_fetch_dict(temp_cat):
    categories = cqry.fetch_dict()
    assert(isinstance(categories, dict))
    assert(len(categories) > 0)
    for cat_code in categories:
        assert isinstance(categories[cat_code], dict)


def test_fetch_by_code(temp_cat):
    assert cqry.fetch_by_code(TEST_CAT_CODE) == TEST_CAT_REC


def test_delete(new_cat):
    assert cqry.delete(TEST_CAT_CODE) == cqry.SUCCESS


def test_delete_doesnt_exist():
    assert cqry.delete(GARBAGE_CAT) == cqry.CAT_DOESNT_EXIST


def test_create_dup_cat(temp_cat):
    assert cqry.add(TEST_CAT_CODE, TEST_CAT_NM) == cqry.CAT_EXISTS


def test_exists(temp_cat):
    """
    Test whether we can tell that a category exists or not.
    """
    assert cqry.exists(TEST_CAT_CODE)
    assert not cqry.exists(GARBAGE_CAT)
