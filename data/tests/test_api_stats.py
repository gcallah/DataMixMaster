from unittest.mock import patch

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


@patch('data.cats.cat_exists', return_value=True)
def test_update_stats_for_api(mock_cat_exists, api, stats):
    """
    Fetches are 0 when we create the stats, so should be one after update.
    Since we aren't setting the error flag, the error totals should still be
    zero.
    """
    astats.update_stats_for_api(apis.TEST_API_ID)
    new_stats = astats.fetch_stats_for_api(apis.TEST_API_ID)
    assert new_stats[astats.FETCHES] == 1
    assert new_stats[astats.ERRORS] == 0
    assert new_stats[astats.CONSEC_ERRORS] == 0


@patch('data.cats.cat_exists', return_value=True)
def test_update_stats_for_api_w_error(mock_cat_exists, api, stats):
    """
    Fetches are 0 when we create the stats, so should be one after update.
    Since we are setting the error flag, the error totals should be 1.
    """
    astats.update_stats_for_api(apis.TEST_API_ID, error=True)
    new_stats = astats.fetch_stats_for_api(apis.TEST_API_ID)
    assert new_stats[astats.FETCHES] == 1
    assert new_stats[astats.ERRORS] == 1
    assert new_stats[astats.CONSEC_ERRORS] == 1


@patch('data.cats.cat_exists', return_value=True)
def test_update_stats_for_api_first_time(mock_cat_exists, api):
    """
    Make sure that we add the stats record if it's not already in the DB.
    We first make sure the stats aren't in the DB, then we do an update, and then
    make sure they are subsequently in the DB.
    (We don't use the `stats` fixture so that there are not stats for this
    API.)
    """
    assert not astats.stats_exist_for_api(apis.TEST_API_ID)
    astats.update_stats_for_api(apis.TEST_API_ID)
    assert astats.stats_exist_for_api(apis.TEST_API_ID)
    astats.del_stats_for_api(apis.TEST_API_ID)


@patch('data.cats.cat_exists', return_value=True)
def test_fetch_stats_for_api(mock_cat_exists, api, stats):
    assert astats.fetch_stats_for_api(apis.TEST_API_ID) is not None


@patch('data.cats.cat_exists', return_value=True)
def test_fetch_stats_for_bad_api(mock_cat_exists, api, stats):
    assert astats.fetch_stats_for_api(BAD_API_ID) is None


@patch('data.cats.cat_exists', return_value=True)
def test_fetch_API_stats(mock_cat_exists, api, stats):
    all_stats = astats.fetch_API_stats()
    assert len(all_stats) > 0
    assert isinstance(all_stats, list)


@patch('data.cats.cat_exists', return_value=True)
def test_stats_exist_for_api(mock_cat_exists, api, stats):
    assert astats.stats_exist_for_api(apis.TEST_API_ID)


@patch('data.cats.cat_exists', return_value=True)
def test_stats_exist_for_bad_api(mock_cat_exists, api, stats):
    assert not astats.stats_exist_for_api(BAD_API_ID)


def test_add_stats_for_bad_api():
    with pytest.raises(ValueError):
        astats.add_stats_for_api(BAD_API_ID)


@patch('data.cats.cat_exists', return_value=True)
def test_add_stats_for_dup_api(mock_cat_exists, api, stats):
    """
    We can't add two stats records for the same API.
    """
    with pytest.raises(ValueError):
        astats.add_stats_for_api(apis.TEST_API_ID)


@patch('data.cats.cat_exists', return_value=True)
def test_add_stats_for_api(mock_cat_exists, api):
    astats.del_stats_for_api(apis.TEST_API_ID)
    assert astats.add_stats_for_api(apis.TEST_API_ID) is not None
    astats.del_stats_for_api(apis.TEST_API_ID)


@patch('data.cats.cat_exists', return_value=True)
def test_del_stats_for_api(mock_cat_exists, api):
    """
    First put the stats in the db.
    Then delete them.
    Then make sure they are gone.
    """
    astats.add_stats_for_api(apis.TEST_API_ID)
    astats.del_stats_for_api(apis.TEST_API_ID)
    assert not astats.stats_exist_for_api(apis.TEST_API_ID)
