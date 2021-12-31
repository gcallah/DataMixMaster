"""
This module tests our code for managing API categories.
"""
import pytest

import data.db_connect as dbc
import data.cats as cats

TEST_CAT_CODE = 'test_cat'
TEST_CAT_NM = 'Test Cat'
GARBAGE_CAT_CODE = 'Cat code that will never be used.'


@pytest.fixture(scope='function')
def cat():
    """
    Category fixture. Creates a category, then deletes it after test runs.
    """
    if dbc.USE_MONGO:
        cats.create_cat(TEST_CAT_CODE, TEST_CAT_NM)
        yield
        cats.del_cat(TEST_CAT_CODE)


def test_fetch_cats(cat):
    if dbc.USE_MONGO:
        categories = cats.fetch_cats()
        assert(isinstance(categories, list))
        assert(len(categories) > 0)

@pytest.mark.skip(
    "Skipping until we develop a fixture to insert test data."
)
def test_fetch_cats_as_dict():
    if dbc.USE_MONGO:
        categories = cats.fetch_cats_as_dict()
        assert(isinstance(categories, dict))
        assert(len(categories) > 0)


def test_cat_exists(cat):
    """
    Test whether we can tell that a category exists or not.
    """
    if dbc.USE_MONGO:
        assert cats.cat_exists(TEST_CAT_CODE)
        assert not cats.cat_exists(GARBAGE_CAT_CODE)
