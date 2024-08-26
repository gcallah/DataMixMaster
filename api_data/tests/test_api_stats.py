from random import randint

from unittest.mock import patch

import pytest

from test_common.patch_locs import (
    CAT_EXISTS,
    SECURITY,
)

import api_data.api_query as aqry
import api_data.api_stats as astats

BAD_API_ID = 'Surely a bad API: '

BIG_NUM = 1_000_000_000_000


def get_rand_api_id(base: str):
    return base + str(BIG_NUM) + str(randint(0, BIG_NUM))


@patch(CAT_EXISTS, return_value=True)
@patch(f'{SECURITY}.feature_password.phrase_ok', return_value=True, autospec=True)
def create_test_api(mock_cat_exists, mock_phrase_ok) -> str:
    """
    Inserts an API into our database. Returns the API's id.
    """
    # delete it in case an earlier test left it around
    try:
        aqry.delete(aqry.TEST_API_ID)
    except ValueError:
        print('No issue; API was not left around.')
    ret = aqry.add(aqry.TEST_API_FLDS)
    # If we try to insert an API that already exists while testing,
    # that is definitly an error that should break the test.
    if ret == aqry.API_EXISTS:
        raise ValueError(f"An API with id (id={aqry.TEST_API_ID}) already exists!")
    return aqry.TEST_API_ID


@pytest.fixture(scope='function')
def api():
    """
    Creates an active API for the tests. Deletes it after the test is finished.
    This code also exist in the APIs test module, but we duplicate it here to
    avoid creating a dependency between test modules!
    """
    create_test_api()
    yield
    aqry.delete(aqry.TEST_API_ID)


@pytest.fixture(scope='function')
def stats():
    # clear out stats in case left by another test
    astats.del_stats_for_api(aqry.TEST_API_ID)
    astats.add_stats_for_api(aqry.TEST_API_ID)
    yield
    astats.del_stats_for_api(aqry.TEST_API_ID)


def test_update_stats_for_api(api, stats):
    """
    Fetches are 0 when we create the stats, so should be one after update.
    Since we aren't setting the error flag, the error totals should still be
    zero.
    """
    astats.update_stats_for_api(aqry.TEST_API_ID)
    new_stats = astats.fetch_stats_for_api(aqry.TEST_API_ID)
    assert new_stats[astats.FETCHES] == 1
    assert new_stats[astats.ERRORS] == 0
    assert new_stats[astats.CONSEC_ERRORS] == 0


def test_update_stats_for_api_w_error(api, stats):
    """
    Fetches are 0 when we create the stats, so should be one after update.
    Since we are setting the error flag, the error totals should be 1.
    """
    astats.update_stats_for_api(aqry.TEST_API_ID, error=True)
    new_stats = astats.fetch_stats_for_api(aqry.TEST_API_ID)
    assert new_stats[astats.FETCHES] == 1
    assert new_stats[astats.ERRORS] == 1
    assert new_stats[astats.CONSEC_ERRORS] == 1


def test_update_stats_for_api_first_time(api):
    """
    Make sure that we add the stats record if it's not already in the DB.
    We first make sure the stats aren't in the DB, then we do an update, and then
    make sure they are subsequently in the DB.
    (We don't use the `stats` fixture so that there are not stats for this
    API.)
    """
    assert not astats.stats_exist_for_api(aqry.TEST_API_ID)
    astats.update_stats_for_api(aqry.TEST_API_ID)
    assert astats.stats_exist_for_api(aqry.TEST_API_ID)
    astats.del_stats_for_api(aqry.TEST_API_ID)


def test_fetch_stats_for_api(api, stats):
    assert astats.fetch_stats_for_api(aqry.TEST_API_ID) is not None


def test_fetch_stats_for_bad_api():
    assert astats.fetch_stats_for_api(get_rand_api_id(BAD_API_ID)) is None


def test_fetch_API_stats(api, stats):
    all_stats = astats.fetch_API_stats()
    assert len(all_stats) > 0
    assert isinstance(all_stats, list)


def test_stats_exist_for_api(api, stats):
    assert astats.stats_exist_for_api(aqry.TEST_API_ID)


def test_stats_exist_for_bad_api():
    assert not astats.stats_exist_for_api(get_rand_api_id(BAD_API_ID))


def test_add_stats_for_bad_api(stats):
    with pytest.raises(ValueError):
        astats.add_stats_for_api(aqry.TEST_API_ID)


def test_add_stats_for_dup_api(api, stats):
    """
    We can't add two stats records for the same API.
    """
    with pytest.raises(ValueError):
        astats.add_stats_for_api(aqry.TEST_API_ID)


def test_add_stats_for_api(api):
    astats.del_stats_for_api(aqry.TEST_API_ID)
    assert astats.add_stats_for_api(aqry.TEST_API_ID) is not None
    astats.del_stats_for_api(aqry.TEST_API_ID)


def test_del_stats_for_api(api):
    """
    First put the stats in the db.
    Then delete them.
    Then make sure they are gone.
    """
    astats.add_stats_for_api(aqry.TEST_API_ID)
    astats.del_stats_for_api(aqry.TEST_API_ID)
    assert not astats.stats_exist_for_api(aqry.TEST_API_ID)
