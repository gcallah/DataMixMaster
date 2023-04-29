
"""
Tests for the ds_repo module.
There is a degree of repetition in these tests that suggests
a higher-level abstraction! (To be realized!)
"""
import pytest
import datasource.category as cat
import datasource.data_repos.data_repo as repo


TEST_CAT_REPO = repo.Categories()
TEST_CAT_CODE = 'TEST'
TEST_CAT = cat.Category(TEST_CAT_CODE, 'Some category')


def test_good_cat_insert():
    TEST_CAT_REPO.insert(TEST_CAT)
    assert TEST_CAT.get_id() in TEST_CAT_REPO
    TEST_CAT_REPO.clear()


def test_bad_cat_insert():
    with pytest.raises(TypeError):
        # anything inserted besides a Category should fail!
        TEST_CAT_REPO.insert(7)


@pytest.mark.skip('Must figure out how to check this with empty db.')
def test_cats_auto_loaded():
    cat_repo = repo.Categories()
    assert repo.A_KNOWN_CAT_CODE in cat_repo


def test_cats_fetch_list():
    assert isinstance(repo.fetch_cats(fmt=repo.LIST), list)


def test_cats_fetch_dict():
    assert isinstance(repo.fetch_cats(fmt=repo.DICT), dict)
