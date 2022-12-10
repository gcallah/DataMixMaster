import pytest

import data.apis as apis
import data.api_stats as astats

BAD_API_ID = 'Surely a bad API!'


@pytest.fixture(scope='function')
def api():
    """
    Creates an active API for the tests. Deletes it after the test is finished.
    This code also exist in the APIs test module, but we duplicate it here to
    avoid creating a dependency between test modules!
    """
    apis.create_test_api()
    yield
    apis.del_api(apis.TEST_API_ID)


@pytest.fixture(scope='function')
def stats():
    astats.add_stats_for_api(apis.TEST_API_ID)
    yield
    astats.del_stats_for_api(apis.TEST_API_ID)


def test_fetch_API_stats(api, stats):
    all_stats = astats.fetch_API_stats()
    assert len(all_stats) > 0
    assert isinstance(all_stats, list)


def test_stats_exist_for_api(api, stats):
    assert astats.stats_exist_for_api(apis.TEST_API_ID)


def test_stats_exist_for_bad_api(api, stats):
    assert not astats.stats_exist_for_api(BAD_API_ID)


def test_add_stats_for_bad_api():
    with pytest.raises(ValueError):
        astats.add_stats_for_api(BAD_API_ID)


def test_add_stats_for_dup_api(api, stats):
    """
    We can't add two stats records for the same API.
    """
    with pytest.raises(ValueError):
        astats.add_stats_for_api(apis.TEST_API_ID)


def test_add_stats_for_api(api):
    astats.del_stats_for_api(apis.TEST_API_ID)
    assert astats.add_stats_for_api(apis.TEST_API_ID) is not None
    astats.del_stats_for_api(apis.TEST_API_ID)


def test_del_stats_for_api(api):
    """
    First put the stats in the db.
    Then delete them.
    Then make sure they are gone.
    """
    astats.add_stats_for_api(apis.TEST_API_ID)
    astats.del_stats_for_api(apis.TEST_API_ID)
    assert not astats.stats_exist_for_api(apis.TEST_API_ID)

