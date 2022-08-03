
"""
Test for data_series.py
"""
import pytest

import pandas as pd

import datasource.col as col
import datasource.data_series as dsrs


@pytest.fixture(scope='function')
def new_dsrs():
    return dsrs.get_test_dseries(dsrs.TEST_DSERS)


def test_good_init():
    new_dsrs = dsrs.DataSeries(dsrs.TEST_SERIES)
    assert isinstance(new_dsrs, dsrs.DataSeries)


@pytest.mark.skip('Must figure out what can make pandas fail here!')
def test_bad_init():
    with pytest.raises(TypeError):
        new_dsrs = dsrs.DataSeries(17)


def test_bad_period(new_dsrs):
    with pytest.raises(ValueError):
        new_dsrs.to_period('Not a good period!')


def test_good_typecast(new_dsrs):
    new_dsrs.typecast(col.FLOAT64)
    assert new_dsrs.get_type() == col.FLOAT64


def test_bad_typecast(new_dsrs):
    with pytest.raises(TypeError):
        new_dsrs.typecast(dict)


def test_equals():
    assert dsrs.TEST_DSERS == dsrs.DataSeries(dsrs.TEST_SERIES)


def test_get_pd_series():
    assert isinstance(dsrs.TEST_DSERS.get_pd_series(), pd.Series)


def test_get_values():
    for i, val in enumerate(dsrs.TEST_DSERS.get_values()):
        assert val == dsrs.TEST_DATA_LIST[i]


def test_normalized_months():
    """
    Testing that we can merely call this function for now.
    This test will be elaborated soon.
    """
    dsrs.TEST_DSERS.normalize_months()


def test_make_test_dseries():
    assert isinstance(dsrs.make_test_dseries([1,2,3]), dsrs.DataSeries)
