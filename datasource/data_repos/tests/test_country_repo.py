
"""
Tests for our country repo.
"""
import pytest

import data.countries as db_cnt
import datasource.country as cnt
import datasource.data_repos.country_repo as crepo

TEST_CNT_REPO = crepo.Countries()
TEST_CODE = 'TST'
TEST_CODE2 = 'TS'
TEST_CNT = cnt.Country(TEST_CODE, 'Some God-forsaken country', TEST_CODE2)


def test_good_cnt_insert():
    TEST_CNT_REPO.insert(TEST_CNT)
    assert TEST_CNT.get_id() in TEST_CNT_REPO
    TEST_CNT_REPO.clear()


def test_bad_cnt_insert():
    with pytest.raises(TypeError):
        # anything inserted besides a Country should fail!
        TEST_CNT_REPO.insert(7)


def test_cnts_fetch_dict():
    assert isinstance(crepo.fetch_countries(), dict)
