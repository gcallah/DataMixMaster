"""
Tests for our category database code.
"""
import data.cat_db as cdb


def test_get_cats():
    """
    The categories must be a dictionary.
    We can assume there is more than 1, else why have them?
    """
    assert isinstance(cdb.get_cats(), dict)
    assert len(cdb.get_cats()) > 1
