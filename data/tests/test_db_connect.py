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


def test_add_fld_to_all():
    """
    Update all records with some new field.
    """
    if dbc.USE_MONGO:
        for i in range(RECS_TO_TEST):
            dbc.insert_doc(TEST_DB, TEST_COLLECT, {'fld0': f'val{i}'})
        dbc.add_fld_to_all(TEST_DB, TEST_COLLECT, NEW_FLD, NEW_VAL)
        for i in range(RECS_TO_TEST):
            rec = dbc.fetch_one(TEST_DB, TEST_COLLECT)
            assert rec[NEW_FLD] == NEW_VAL
