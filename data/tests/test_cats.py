"""
This module tests our code for managing API categories.
"""
import pytest

import data.cats as cats

TEST_CAT_CODE = 'test_cat'
TEST_CAT_NM = 'Test Cat'
GARBAGE_CAT = 'Cat code that will never be used.'


@pytest.fixture(scope='function')
def temp_cat():
    """
    Category fixture. Creates a category, then deletes it after test runs.
    """
    cats.create_cat(TEST_CAT_CODE, TEST_CAT_NM)
    yield
    cats.del_cat(TEST_CAT_CODE)


@pytest.fixture(scope='function')
def new_cat():
    """
    Category fixture. Creates a category, but does NOT delete it.
    """
    cats.create_cat(TEST_CAT_CODE, TEST_CAT_NM)


def test_fetch_cats(temp_cat):
    categories = cats.fetch_cats()
    assert(isinstance(categories, list))
    assert(len(categories) > 0)


def test_fetch_cats_as_dict(temp_cat):
    categories = cats.fetch_cats_as_dict()
    assert(isinstance(categories, dict))
    assert(len(categories) > 0)
    for cat_code in categories:
        assert isinstance(categories[cat_code], str)


def test_del_cat(new_cat):
    assert cats.del_cat(TEST_CAT_CODE) == cats.SUCCESS


def test_del_cat_doesnt_exist():
    assert cats.del_cat(GARBAGE_CAT) == cats.CAT_DOESNT_EXIST


def test_create_dup_cat(temp_cat):
    assert cats.create_cat(TEST_CAT_CODE, TEST_CAT_NM) == cats.CAT_EXISTS


def test_cat_exists(temp_cat):
    """
    Test whether we can tell that a category exists or not.
    """
    assert cats.cat_exists(TEST_CAT_CODE)
    assert not cats.cat_exists(GARBAGE_CAT)
