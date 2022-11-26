
"""
Test for data_series.py
"""
import pytest

import pandas as pd

import common.time_fmts as tfmt

import datasource.col as col
import datasource.data_series as dsrs
import datasource.freq as frq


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


def test_get_time_unit(new_dsrs):
    assert new_dsrs.get_time_unit() == frq.get_unit(dsrs.TEST_TIME_UNIT)


def test_bad_to_period(new_dsrs):
    with pytest.raises(ValueError):
        new_dsrs.to_period('Not a good period!')


def test_to_period_month(new_dsrs):
    new_dsrs.to_period(frq.MONTHLY)
    assert new_dsrs.get_time_unit() == tfmt.MONTH


def test_to_period_quarter(new_dsrs):
    """
    The pandas value for the time unit for a quarter is a longer
    string than just 'Q', thus the `startswith`.
    """
    new_dsrs.to_period(frq.QUARTERLY)
    assert new_dsrs.get_time_unit().startswith(tfmt.QUARTER)


def test_to_period_year(new_dsrs):
    """
    Pandas here starts the correct string with an 'A'.
    """
    new_dsrs.to_period(frq.ANNUALLY)
    assert new_dsrs.get_time_unit().startswith(tfmt.ANNUAL)


def test_get_type(new_dsrs):
    assert new_dsrs.get_type() == col.INT64


def test_good_typecast(new_dsrs):
    for new_type in col.get_valid_types():
        new_dsrs.typecast(new_type)
        assert new_dsrs.get_type() == new_type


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


def test_get_index(new_dsrs):
    assert isinstance(new_dsrs.get_index(), pd.Index)


def test_make_test_dseries():
    assert isinstance(dsrs.make_test_dsers([1,2,3]), dsrs.DataSeries)


def test_iter():
    input_data = ['a','b','c']
    dsers = dsrs.make_test_dsers(input_data)
    iter_result = [x for x in iter(dsers)]
    assert iter_result == input_data


def test_resample(new_dsrs):
    """
    This method returns a deferred operation, so we can't actually check more
    than that we get the right type back.
    """
    resampler = new_dsrs.resample(frq.WEEKLY)
    assert isinstance(resampler, pd.core.resample.DatetimeIndexResampler)


def test_apply_func():
    dsers = dsrs.make_test_dsers([1, 2])
    dsers.apply_func(lambda x: 2 * x)
    assert 2 in dsers
    assert 4 in dsers
