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


def test_get_apis_by_cat():
    """
    We assume the TEST_CAT_KEY will return at least one API,
    and the NONSENSE_CAT_KEY will return 0.
    """
    apis = adb.get_apis_by_cat(adb.TEST_CAT_KEY)
    assert isinstance(apis, list)
    assert len(apis) >= 1
    no_apis = adb.get_apis_by_cat(adb.NONSENSE_CAT_KEY)
    assert len(no_apis) == 0
