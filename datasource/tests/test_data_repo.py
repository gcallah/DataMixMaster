
"""
Tests for the ds_cache module.
"""
import pytest
import datasource.data_source as dsrc
import datasource.category as cat
import datasource.data_repo as repo


BAD_ID = 'We should never get this as an ID!'

TEST_DS_REPO = repo.DataSources()
# These get random huge IDs so they should be different!
TEST_DSRC = dsrc.get_test_data_source()
TEST_DSRC2 = dsrc.get_test_data_source()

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


def test_cats_auto_loaded():
    cat_repo = repo.Categories()
    print(f'{cat_repo=}')
    assert repo.A_KNOWN_CAT_CODE in cat_repo


def test_cats_fetch_list():
    assert isinstance(repo.fetch_cats(fmt=repo.LIST), list)


def test_cats_fetch_dict():
    assert isinstance(repo.fetch_cats(fmt=repo.DICT), dict)


def test_good_ds_insert():
    TEST_DS_REPO.insert(TEST_DSRC)
    TEST_DS_REPO.insert(TEST_DSRC2)
    assert TEST_DSRC.get_id() in TEST_DS_REPO
    TEST_DS_REPO.clear()


def test_bad_ds_insert():
    with pytest.raises(TypeError):
        # anything inserted besides a DataSource should fail!
        TEST_DS_REPO.insert(7)


def test_clear():
    TEST_DS_REPO.insert(TEST_DSRC)
    TEST_DS_REPO.clear()
    assert len(TEST_DS_REPO) == 0


def test_contains():
    TEST_DS_REPO.insert(TEST_DSRC)
    assert TEST_DSRC.get_id() in TEST_DS_REPO
    TEST_DS_REPO.clear()


def test_doesnt_contain():
    assert BAD_ID not in TEST_DS_REPO


def test_good_get():
    TEST_DS_REPO.insert(TEST_DSRC)
    # The data source ought to come back out as it went in...
    # unless we were to do something like populate it.
    assert TEST_DS_REPO.get_doc(TEST_DSRC.get_id()) == TEST_DSRC
    TEST_DS_REPO.clear()


def test_bad_get():
    assert TEST_DS_REPO.get_doc(BAD_ID) is None

def test_remove():
    TEST_DS_REPO.insert(TEST_DSRC)
    TEST_DS_REPO.remove(TEST_DSRC.get_id())
    assert TEST_DSRC.get_id() not in TEST_DS_REPO

