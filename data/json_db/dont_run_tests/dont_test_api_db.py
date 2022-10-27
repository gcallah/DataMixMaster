"""
Tests for our category database code.
"""
import data.json_db.api_db as adb


def test_get_all_apis():
    """
    Testing fetching APIs.
    Should be a dictionary, with len > 1.
    """
    assert isinstance(adb.get_apis(), dict)
    assert len(adb.get_apis()) > 1


def test_get_active_apis():
    """
    Testing fetching active APIs.
    Should be a dictionary, with len <= get all APIs.
    """
    active_apis = adb.get_apis(active_only=True)
    all_apis = adb.get_apis()
    assert isinstance(active_apis, dict)
    assert len(active_apis) <= len(all_apis)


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
    assert isinstance(apis, dict)
    assert len(apis) >= 1
    no_apis = adb.get_apis_by_cat(adb.NONSENSE_CAT_KEY)
    assert len(no_apis) == 0
