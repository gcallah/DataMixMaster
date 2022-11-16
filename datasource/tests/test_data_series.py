
"""
Test for data_series.py
"""
import pytest

import pandas as pd

import common.time_fmts as tfmt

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


def test_is_valid_sampling_func():
    assert dsrs.is_valid_sampling_func(dsrs.sample_func())


def test_is_not_valid_sampling_func():
    assert not dsrs.is_valid_sampling_func(test_is_not_valid_sampling_func)


def test_floor_month():
    series = dsrs.TEST_MIDMONTH_SERIES.copy()
    assert dsrs.TEST_START_DATE not in str(series.index[0])
    dsrs.floor_month(series)
    assert dsrs.TEST_START_DATE in str(series.index[0])


def test_floor_year():
    series = dsrs.TEST_MIDYEAR_SERIES.copy()
    assert dsrs.TEST_START_DATE not in str(series.index[0])
    dsrs.floor_year(series)
    assert dsrs.TEST_START_DATE in str(series.index[0])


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


def test_make_test_dseries():
    assert isinstance(dsrs.make_test_dsers([1,2,3]), dsrs.DataSeries)


def test_iter():
    input_data = ['a','b','c']
    dsers = dsrs.make_test_dsers(input_data)
    iter_result = [x for x in iter(dsers)]
    assert iter_result == input_data


def test_apply_func():
    dsers = dsrs.make_test_dsers([1, 2])
    dsers.apply_func(lambda x: 2*x)
    assert 2 in dsers
    assert 4 in dsers
