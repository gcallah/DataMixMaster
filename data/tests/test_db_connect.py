"""
This module tests our code for managing API categories.
"""
import pytest

import data.db_connect as dbc

TEST_DB = 'test_db'
TEST_COLLECT = 'test_collect'

RECS_TO_TEST = 10  # 10 is arbitrary!

NEW_FLD = 'fld1'
NEW_VAL = 'flooby!'


@pytest.fixture(scope='function')
def some_docs():
    """
    General mongo test fixture.
    Creates a bunch o' docs, then deletes them after test runs.
    """
    for i in range(RECS_TO_TEST):
        dbc.insert_doc(TEST_DB, TEST_COLLECT, {'fld0': f'val{i}'})
    yield
    for i in range(RECS_TO_TEST):
        dbc.del_one(TEST_DB, TEST_COLLECT, filters={'fld0': f'val{i}'})


def test_add_fld_to_all(some_docs):
    """
    Update all records with some new field.
    """
    dbc.add_fld_to_all(TEST_DB, TEST_COLLECT, NEW_FLD, NEW_VAL)
    for i in range(RECS_TO_TEST):
        rec = dbc.fetch_one(TEST_DB, TEST_COLLECT)
        assert rec[NEW_FLD] == NEW_VAL
