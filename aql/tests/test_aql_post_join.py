"""
Tests for aql_post_join code.
"""

import pytest

import aql_entities as aent
import aql_post_join as apj

TEST_TITLE = 'AQL Test Title'
# when your exec() needs a DataSet:
GOOD_DS_KWARGS = {aent.DS: aent.TEST_DATA_SET,
                  aent.DSS: [aent.TEST_DATA_SET]}

TEST_SORT_ORDER = apj.ASC


@pytest.fixture(scope='function')
def new_start():
    return apj.Start('01/01/2020')


@pytest.fixture(scope='function')
def new_sort():
    return apj.Sort(TEST_SORT_ORDER)


@pytest.fixture(scope='function')
def new_missing_data():
    return apj.MissingData(apj.STRIP_NAN)


def test_miss_data_init():
    """
    We must construct this with a valid filter.
    """
    assert isinstance(apj.MissingData(apj.STRIP_NAN), apj.MissingData)


def test_miss_data_bad_init():
    """
    We must construct this with a valid filter.
    """
    with pytest.raises(ValueError):
        apj.MissingData('Not a filter')


def test_miss_data_exec(new_missing_data):
    assert isinstance(new_missing_data.exec(**GOOD_DS_KWARGS), aent.DataSet)


def test_miss_data_exec_bad_kwargs(new_missing_data):
    with pytest.raises(ValueError):
        new_missing_data.exec(floobie='woobie', scooby='doo')


def test_orient_init():
    assert isinstance(apj.Orient(apj.DEF_ORIENT), apj.Orient)


def test_orient_bad_init():
    with pytest.raises(ValueError):
        apj.Orient('Not a valid orientation!')


def test_sort_init():
    assert isinstance(apj.Sort(apj.ASC), apj.Sort)


def test_sort_bad_init():
    with pytest.raises(ValueError):
        apj.Sort('Not a valid sort!')


def test_sort_exec(new_sort):
     new_ds = new_sort.exec(**GOOD_DS_KWARGS)
     assert isinstance(new_ds, aent.DataSet)
     assert new_ds.is_sorted(TEST_SORT_ORDER)


def test_sort_exec_bad_kwargs(new_sort):
    with pytest.raises(ValueError):
        new_sort.exec(floobie='woobie', scooby='doo')


def test_title_exec():
    title = apj.Title(TEST_TITLE)
    new_ds = title.exec(**GOOD_DS_KWARGS)
    assert isinstance(new_ds, aent.DataSet)
    assert new_ds.get_title() == TEST_TITLE


def test_title_exec_bad_kwargs():
    title = apj.Title(TEST_TITLE)
    with pytest.raises(ValueError):
        title.exec(floobie='woobie', scooby='doo')


def test_start_init():
    assert isinstance(apj.Start('01/01/2020'), apj.Start)


def test_start_bad_init():
    with pytest.raises(ValueError):
        apj.Start('66/66/2020')


def test_start_exec(new_start):
    assert isinstance(new_start.exec(**GOOD_DS_KWARGS), aent.DataSet)


def test_start_exec_bad_kwargs(new_start):
    with pytest.raises(ValueError):
        new_start.exec(floobie='woobie', scooby='doo')


