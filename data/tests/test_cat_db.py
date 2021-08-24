"""
Tests for our category database code.
"""
import data.cat_db as cdb


def test_get_cats():
    assert isinstance(cdb.get_cats(), dict)
