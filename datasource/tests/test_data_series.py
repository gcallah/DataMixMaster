
"""
Test for data_series.py
"""
import numpy as np
import pytest

import pandas as pd

import common.time_fmts as tfmt

import datasource.col as col
import datasource.data_series as dsrs
import datasource.freq as frq


@pytest.fixture(scope='function')
def new_dseries():
    return dsrs.get_test_dseries(dsrs.TEST_DSERS)


def test_good_init():
    new_dseries = dsrs.DataSeries(dsrs.TEST_SERIES)
    assert isinstance(new_dseries, dsrs.DataSeries)


@pytest.mark.skip('Must figure out what can make pandas fail here!')
def test_bad_init():
    with pytest.raises(TypeError):
        new_dseries = dsrs.DataSeries(17)


def test_is_valid_sampling_func():
    assert dsrs.is_valid_sampling_func(dsrs.sample_func())


def test_is_not_valid_sampling_func():
    assert not dsrs.is_valid_sampling_func(test_is_not_valid_sampling_func)


def test_get_time_unit(new_dseries):
    assert new_dseries.get_time_unit() == frq.get_unit(dsrs.TEST_TIME_UNIT)


def test_bad_to_period(new_dseries):
    with pytest.raises(ValueError):
        new_dseries.to_period('Not a good period!')


def test_to_period_month(new_dseries):
    new_dseries.to_period(frq.MONTHLY)
    assert new_dseries.get_time_unit() == tfmt.MONTH


def test_to_period_quarter(new_dseries):
    """
    The pandas value for the time unit for a quarter is a longer
    string than just 'Q', thus the `startswith`.
    """
    new_dseries.to_period(frq.QUARTERLY)
    assert new_dseries.get_time_unit().startswith(tfmt.QUARTER)


def test_to_period_year(new_dseries):
    """
    Pandas here starts the correct string with an 'A'.
    """
    new_dseries.to_period(frq.ANNUALLY)
    assert new_dseries.get_time_unit().startswith(tfmt.ANNUAL)


def test_get_type(new_dseries):
    assert new_dseries.get_type() == col.INT64


def test_good_typecast(new_dseries):
    for new_type in col.get_valid_types():
        new_dseries.typecast(new_type)
        assert new_dseries.get_type() == new_type


def test_bad_typecast(new_dseries):
    with pytest.raises(TypeError):
        new_dseries.typecast(dict)


def test_equals():
    assert dsrs.TEST_DSERS == dsrs.DataSeries(dsrs.TEST_SERIES)


def test_get_pd_series():
    assert isinstance(dsrs.TEST_DSERS.get_pd_series(), pd.Series)


def test_get_values():
    for i, val in enumerate(dsrs.TEST_DSERS.get_values()):
        assert val == dsrs.TEST_DATA_LIST[i]


def test_get_index(new_dseries):
    assert isinstance(new_dseries.get_index(), pd.Index)


def test_iter():
    input_data = ['a','b','c']
    dsers = dsrs.make_test_dsers3(input_data)
    iter_result = [x for x in iter(dsers)]
    assert iter_result == input_data


def test_resample(new_dseries):
    """
    This method returns a deferred operation, so we can't actually check more
    than that we get the right type back.
    """
    resampler = new_dseries.resample(frq.WEEKLY)
    assert isinstance(resampler, pd.core.resample.DatetimeIndexResampler)


def test_aggregate():
    dseries = dsrs.make_test_dsers3([1, 2, 4])
    resampler = dseries.resample(frq.QUARTERLY)
    dseries.aggregate(resampler, dsrs.SUM)
    assert dseries[0] == 1 + 2 + 4


def test_fwd_fill():
    """
    We are going from a monthly to a weekly series.
    Therefore, at least elements two and three should have the value of the
    first month. We can't say a lot more, because of the variable number of
    weeks in a month.
    """
    dseries = dsrs.make_test_dsers3([1, 2, 4])
    resampler = dseries.resample(frq.WEEKLY)
    dseries.fwd_fill(resampler)
    assert dseries[1] == 1
    assert dseries[2] == 1


def test_to_dateindex(new_dseries):
    """
    Change new_dseries to have a period index, then see if changing it back works.
    """
    new_dseries.to_period(freq=frq.QUARTERLY)
    new_dseries.to_dateindex()
    assert isinstance(new_dseries.get_index(), pd.DatetimeIndex)


def test_fill_missing_fwd_fill():
    dseries = dsrs.make_test_dsers3([1, np.NaN, 4])
    dseries.fill_missing(method=dsrs.FWD_FILL)
    assert dseries[1] == 1


def test_fill_missing_back_fill():
    dseries = dsrs.make_test_dsers3([1, np.NaN, 4])
    dseries.fill_missing(method=dsrs.BACK_FILL)
    assert dseries[1] == 4


def test_apply_func():
    dsers = dsrs.make_test_dsers3([1, 2, 3])
    dsers.apply_func(lambda x: 2 * x)
    assert 2 in dsers
    assert 4 in dsers
    assert 6 in dsers
