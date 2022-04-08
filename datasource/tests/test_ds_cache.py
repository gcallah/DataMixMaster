
"""
Tests for the ds_cache module.
"""
import pytest
import datasource.data_source as dsrc
import datasource.ds_cache as dcache


BAD_ID = 'We should never get this as an ID!'

test_cache = dcache.DSCache()
test_dsrc = dsrc.get_test_data_source()


def test_good_insert():
    test_cache.insert(test_dsrc)
    # The cache ought to have one more item!
    assert test_dsrc.get_id() in test_cache
    test_cache.clear()


def test_bad_insert():
    with pytest.raises(TypeError):
        # anything inserted besides a DataSource should fail!
        test_cache.insert(7)


def test_clear():
    test_cache.insert(test_dsrc)
    test_cache.clear()
    assert len(test_cache) == 0


def test_contains():
    test_cache.insert(test_dsrc)
    assert test_dsrc.get_id() in test_cache
    test_cache.clear()


def test_doesnt_contain():
    assert BAD_ID not in test_cache


def test_good_get():
    test_cache.insert(test_dsrc)
    # The data source ought to come back out as it went in...
    # unless we were to do something like populate it.
    assert test_cache.get_src(test_dsrc.get_id()) == test_dsrc
    test_cache.clear()


def test_bad_get():
    assert test_cache.get_src(BAD_ID) is None

def test_remove():
    test_cache.insert(test_dsrc)
    test_cache.remove(test_dsrc.get_id())
    assert test_dsrc.get_id() not in test_cache

