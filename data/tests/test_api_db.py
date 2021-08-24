"""
Tests for our category database code.
"""
import data.api_db as adb


def test_get_cats():
    """
    The categories must be a dictionary.
    We can assume there is more than 1, else why have them?
    """
    assert isinstance(adb.get_cats(), dict)
    assert len(adb.get_cats()) > 1
