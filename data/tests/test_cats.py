"""
This module tests our code for managing API categories.
"""
import pytest

import data.db_connect as dbc
import data.cats as cats

TEST_CAT_CODE = 'test_cat'
TEST_CAT_NM = 'Test Cat'


@pytest.fixture(scope='function')
def cat():
    """
    Session fixture. Rolls back all DB changes - even committed ones.
    """
    if dbc.USE_MONGO:
        cats.create_cat(TEST_CAT_CODE, TEST_CAT_NM)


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
