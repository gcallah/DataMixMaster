
"""
Test for data_series.py
"""
import numpy as np
import datetime as dt

import pytest

import pandas as pd

import backendcore.common.time_fmts as tfmt
from backendcore.common.time_fmts import DAYS_PER_WEEK, MONTHS_PER_QTR, MONTHS_PER_YEAR
from backendcore.common.time_fmts import QTRS_PER_YEAR, DAYS_PER_YEAR, WEEKS_PER_YEAR
from backendcore.common.time_fmts import DAYS_PER_MONTH, WEEKS_PER_MONTH, WEEKS_PER_QTR
from backendcore.common.time_fmts import DAYS_PER_QTR

import data.freq as frq

import datasource.col as col
import datasource.date_index as di
import datasource.data_series as dsrs


@pytest.fixture(scope='function')
def new_dseries():
    return dsrs.get_test_dseries(dsrs.TEST_DSERS)


def test_good_init():
    dseries = dsrs.DataSeries(dsrs.TEST_SERIES)
    assert isinstance(dseries, dsrs.DataSeries)


@pytest.mark.skip('Must figure out what can make pandas fail here!')
def test_bad_init():
    with pytest.raises(TypeError):
        dsrs.DataSeries(17)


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
    """
    We can get a value like 'ME' here.
    """
    new_dseries.to_period(frq.MONTHLY)
    assert new_dseries.get_time_unit() == tfmt.MONTH


def test_to_period_quarter(new_dseries):
    """
    The pandas value for the time unit for a quarter is a longer
    string than just 'Q', thus the `startswith`.
    """
    new_dseries.to_period(frq.QUARTERLY)
    assert new_dseries.get_time_unit() == tfmt.QUARTER


def test_to_period_year(new_dseries):
    """
    Pandas here starts the correct string with an 'A'.
    """
    new_dseries.to_period(frq.ANNUALLY)
    assert new_dseries.get_time_unit() == tfmt.ANNUAL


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
    dsers = dsrs.make_test_dsers(input_data)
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
    dseries = dsrs.make_test_dsers([1, 2, 4])
    resampler = dseries.resample(frq.QUARTERLY)
    dseries.aggregate(resampler, dsrs.SUM)
    assert dseries[0] == 1 + 2 + 4


def test_fwd_fill_method_m2w():
    """
    We are going from a monthly to a weekly series.
    Therefore, at least elements two and three should have the value of the
    first month. We can't say a lot more, because of the variable number of
    weeks in a month.
    """
    dseries = dsrs.make_test_dsers([1, 2, 4])
    resampler = dseries.resample(frq.WEEKLY)
    dseries.fwd_fill(resampler)
    assert dseries[1] == 1
    assert dseries[2] == 1


def test_fwd_fill_func_m2w():
    """
    We are going from a monthly to a weekly series.
    Therefore, at least elements two and three should have the value of the
    first month. We can't say a lot more, because of the variable number of
    weeks in a month.
    """
    dseries = dsrs.make_test_dsers([1, 2, 4])
    dsrs.fwd_fill(dseries, frq.WEEKLY, frq.MONTHLY, '', rolling=False)
    assert dseries[1] == 1
    assert dseries[2] == 1


ASC_TEST_DATA = [1, 2, 4]
DESC_TEST_DATA = [4, 2, 1]


def test_fwd_fill_func_w2d_rolling():
    """
    We are going from a weekly to a daily series.
    """
    dseries = dsrs.make_test_dsers(ASC_TEST_DATA, index=di.TEST_QTR_DATE_INDEX)
    dsrs.fwd_fill(dseries, frq.DAILY, frq.WEEKLY, '', rolling=True)
    for i in range(len(dseries)):
        assert dseries[i] >= ASC_TEST_DATA[0]
        if i < len(dseries) - DAYS_PER_WEEK - 1:  # can't do this for last month!
            test_data_idx = int(i // DAYS_PER_WEEK) + 1
            if test_data_idx < len(ASC_TEST_DATA):
                assert dseries[i] <= ASC_TEST_DATA[test_data_idx]
        else:
            assert dseries[i] <= ASC_TEST_DATA[-1]


def test_fwd_fill_func_m2w_rolling():
    """
    We are going from a monthly to a weekly series.
    Testing rolling average forward fill. The numbers here should come in
    between the earlier values.
    But the first four will all be only the init value, so we need a minus
    one in the comp.
    """
    dseries = dsrs.make_test_dsers(ASC_TEST_DATA)
    # It's weird we have to keep flooring these series: we must come
    # to understand why pandas shifts them to the end of the month.
    dseries.floor(frq.MONTHLY)
    dsrs.fwd_fill(dseries, frq.WEEKLY, frq.MONTHLY, '', rolling=True)
    for i in range(len(dseries) - 2):
        data_index = i // int(WEEKS_PER_MONTH)
        upper_val = ASC_TEST_DATA[data_index]
        assert dseries[i] <= upper_val
        lower_val = ASC_TEST_DATA[0]
        if i >= WEEKS_PER_MONTH:
            lower_val = ASC_TEST_DATA[data_index - 1]
        assert dseries[i] >= lower_val


def test_fwd_fill_func_m2w_rolling_desc():
    """
    We are just going to test one descending series, since the ascending ones
    are thoroughly tested, so this should suffice.
    We are going from a monthly to a weekly series.
    Testing rolling average forward fill. The numbers here should come in
    between the earlier values.
    But the first four will all be only the init value, so we need a minus
    one in the comp.
    """
    dseries = dsrs.make_test_dsers(DESC_TEST_DATA)
    # It's weird we have to keep flooring these series: we must come
    # to understand why pandas shifts them to the end of the month.
    dseries.floor(frq.MONTHLY)
    dsrs.fwd_fill(dseries, frq.WEEKLY, frq.MONTHLY, '', rolling=True)
    for i in range(len(dseries) - 2):
        data_index = i // int(WEEKS_PER_MONTH)
        lower_val = DESC_TEST_DATA[data_index]
        assert dseries[i] >= lower_val
        upper_val = DESC_TEST_DATA[0]
        if i >= WEEKS_PER_MONTH:
            upper_val = DESC_TEST_DATA[data_index - 1]
        assert dseries[i] <= upper_val


def test_fwd_fill_func_m2d_rolling():
    """
    We are going from a monthly to a daily series.
    """
    dseries = dsrs.make_test_dsers(ASC_TEST_DATA, index=di.TEST_QTR_DATE_INDEX)
    dsrs.fwd_fill(dseries, frq.DAILY, frq.QUARTERLY, '', rolling=True)
    for i in range(len(dseries)):
        assert dseries[i] >= ASC_TEST_DATA[0]
        if i < len(dseries) - DAYS_PER_MONTH - 1:  # can't do this for last month!
            test_data_idx = int(i // DAYS_PER_MONTH) + 1
            if test_data_idx < len(ASC_TEST_DATA):
                assert dseries[i] <= ASC_TEST_DATA[test_data_idx]
        else:
            assert dseries[i] <= ASC_TEST_DATA[-1]


def test_fwd_fill_func_q2m():
    """
    We are going from a quarterly to a monthly series.
    """
    dseries = dsrs.make_test_dsers(ASC_TEST_DATA, index=di.TEST_QTR_DATE_INDEX)
    dsrs.fwd_fill(dseries, frq.MONTHLY, frq.QUARTERLY, '', rolling=False)
    for i in range(len(dseries)):
        assert dseries[i] == ASC_TEST_DATA[i // MONTHS_PER_QTR]


def test_fwd_fill_func_q2m_rolling():
    """
    We are going from a quarterly to a monthly series.
    """
    dseries = dsrs.make_test_dsers(ASC_TEST_DATA, index=di.TEST_QTR_DATE_INDEX)
    dsrs.fwd_fill(dseries, frq.MONTHLY, frq.QUARTERLY, '', rolling=True)
    for i in range(len(dseries)):
        assert dseries[i] >= ASC_TEST_DATA[0]
        if i < len(dseries) - MONTHS_PER_QTR:  # can't do this for last qtr!
            assert dseries[i] <= ASC_TEST_DATA[(i // MONTHS_PER_QTR) + 1]
        else:
            assert dseries[i] <= ASC_TEST_DATA[-1]


def test_fwd_fill_func_q2w_rolling():
    """
    We are going from a quarterly to a weekly series.
    """
    dseries = dsrs.make_test_dsers(ASC_TEST_DATA, index=di.TEST_QTR_DATE_INDEX)
    dsrs.fwd_fill(dseries, frq.WEEKLY, frq.QUARTERLY, '', rolling=True)
    for i in range(len(dseries)):
        assert dseries[i] >= ASC_TEST_DATA[0]
        if i < len(dseries) - WEEKS_PER_QTR - 1:  # can't do this for last qtr!
            test_data_idx = int(i // WEEKS_PER_QTR) + 1
            if test_data_idx < len(ASC_TEST_DATA):
                assert dseries[i] <= ASC_TEST_DATA[test_data_idx]
        else:
            assert dseries[i] <= ASC_TEST_DATA[-1]


def test_fwd_fill_func_q2d_rolling():
    """
    We are going from a quarterly to a daily series.
    """
    dseries = dsrs.make_test_dsers(ASC_TEST_DATA, index=di.TEST_QTR_DATE_INDEX)
    dsrs.fwd_fill(dseries, frq.DAILY, frq.QUARTERLY, '', rolling=True)
    for i in range(len(dseries)):
        assert dseries[i] >= ASC_TEST_DATA[0]
        if i < len(dseries) - DAYS_PER_QTR - 1:  # can't do this for last qtr!
            test_data_idx = int(i // DAYS_PER_QTR) + 1
            if test_data_idx < len(ASC_TEST_DATA):
                assert dseries[i] <= ASC_TEST_DATA[test_data_idx]
        else:
            assert dseries[i] <= ASC_TEST_DATA[-1]


def test_fwd_fill_func_y2q_rolling():
    """
    We are going from a yearly to a quarterly series.
    """
    dseries = dsrs.make_test_dsers(ASC_TEST_DATA, index=di.TEST_YEAR_DATE_INDEX)
    dsrs.fwd_fill(dseries, frq.QUARTERLY, frq.ANNUALLY, '', rolling=True)
    for i in range(len(dseries)):
        assert dseries[i] >= ASC_TEST_DATA[0]
        if i < len(dseries) - QTRS_PER_YEAR:  # can't do this for last year!
            assert dseries[i] <= ASC_TEST_DATA[(i // QTRS_PER_YEAR) + 1]
        else:
            assert dseries[i] <= ASC_TEST_DATA[-1]


def test_fwd_fill_func_y2m_rolling():
    """
    We are going from a yearly to a monthly series.
    """
    dseries = dsrs.make_test_dsers(ASC_TEST_DATA, index=di.TEST_YEAR_DATE_INDEX)
    dsrs.fwd_fill(dseries, frq.MONTHLY, frq.ANNUALLY, '', rolling=True)
    for i in range(len(dseries)):
        assert dseries[i] >= ASC_TEST_DATA[0]
        if i < len(dseries) - MONTHS_PER_YEAR:  # can't do this for last year!
            assert dseries[i] <= ASC_TEST_DATA[(i // MONTHS_PER_YEAR) + 1]
        else:
            assert dseries[i] <= ASC_TEST_DATA[-1]


def test_fwd_fill_func_y2w_rolling():
    """
    We are going from a yearly to a weekly series.
    """
    weeks_per_year = int(WEEKS_PER_YEAR)
    dseries = dsrs.make_test_dsers(ASC_TEST_DATA, index=di.TEST_YEAR_DATE_INDEX)
    dsrs.fwd_fill(dseries, frq.WEEKLY, frq.ANNUALLY, '', rolling=True)
    for i in range(len(dseries)):
        assert dseries[i] >= ASC_TEST_DATA[0]
        if i < len(dseries) - weeks_per_year:  # can't do this for last year!
            test_data_idx = (i // weeks_per_year) + 1
            if test_data_idx < len(ASC_TEST_DATA):
                assert dseries[i] <= ASC_TEST_DATA[test_data_idx]
        else:
            assert dseries[i] <= ASC_TEST_DATA[-1]


def test_fwd_fill_func_y2d_rolling():
    """
    We are going from a yearly to a daily series.
    """
    days_per_year = int(DAYS_PER_YEAR)
    dseries = dsrs.make_test_dsers(ASC_TEST_DATA, index=di.TEST_YEAR_DATE_INDEX)
    dsrs.fwd_fill(dseries, frq.DAILY, frq.ANNUALLY, '', rolling=True)
    for i in range(len(dseries)):
        assert dseries[i] >= ASC_TEST_DATA[0]
        if i < len(dseries) - days_per_year:  # can't do this for last year!
            test_data_idx = (i // days_per_year) + 1
            if test_data_idx < len(ASC_TEST_DATA):
                assert dseries[i] <= ASC_TEST_DATA[test_data_idx]
        else:
            assert dseries[i] <= ASC_TEST_DATA[-1]


def test_fill_missing_fwd_fill():
    """
    The missing value should be filled in from the previous.
    """
    dseries = dsrs.make_test_dsers([1, np.nan, 4])
    dseries.fill_missing(method=dsrs.FWD_FILL)
    assert dseries[1] == 1


def test_fill_missing_back_fill():
    """
    The missing value should be filled in from the next one.
    """
    dseries = dsrs.make_test_dsers([1, np.nan, 4])
    dseries.fill_missing(method=dsrs.BACK_FILL)
    assert dseries[1] == 4


def test_to_dateindex(new_dseries):
    """
    Change new_dseries to have a period index, then see if changing it back works.
    """
    new_dseries.to_period(freq=frq.QUARTERLY)
    new_dseries.to_dateindex()
    assert isinstance(new_dseries.get_index(), pd.DatetimeIndex)


def test_apply_func():
    dseries = dsrs.make_test_dsers([1, 2, 3])
    dseries.apply_func(lambda x: 2 * x)
    dseries[0] == 2
    dseries[1] == 4
    dseries[2] == 6


"""
OK, we're going to test a good sampling of conversion factors, and give an
idea of approximately what kind of accuracy we are dealing with.
"""


def test_get_conv_factor_q2m():
    cfact = dsrs.get_conv_factor(frq.Freq(frq.QUARTERLY),
                                 frq.Freq(frq.MONTHLY))
    assert cfact == pytest.approx(MONTHS_PER_QTR)


def test_get_conv_factor_m2q():
    cfact = dsrs.get_conv_factor(frq.Freq(frq.MONTHLY),
                                 frq.Freq(frq.QUARTERLY))
    assert cfact == pytest.approx(1 / MONTHS_PER_QTR)


def test_get_conv_factor_y2m():
    cfact = dsrs.get_conv_factor(frq.Freq(frq.ANNUALLY),
                                 frq.Freq(frq.MONTHLY))
    assert cfact == pytest.approx(MONTHS_PER_YEAR, .01)


def test_get_conv_factor_m2y():
    cfact = dsrs.get_conv_factor(frq.Freq(frq.MONTHLY),
                                 frq.Freq(frq.ANNUALLY))
    assert cfact == pytest.approx(1 / MONTHS_PER_YEAR, .01)


def test_get_conv_factor_y2q():
    cfact = dsrs.get_conv_factor(frq.Freq(frq.ANNUALLY),
                                 frq.Freq(frq.QUARTERLY))
    assert cfact == pytest.approx(QTRS_PER_YEAR, .01)


def test_get_conv_factor_q2y():
    cfact = dsrs.get_conv_factor(frq.Freq(frq.QUARTERLY),
                                 frq.Freq(frq.ANNUALLY))
    assert cfact == pytest.approx(1 / QTRS_PER_YEAR, .01)


def test_get_conv_factor_y2w():
    cfact = dsrs.get_conv_factor(frq.Freq(frq.ANNUALLY),
                                 frq.Freq(frq.WEEKLY))
    assert cfact == pytest.approx(WEEKS_PER_YEAR, .01)


def test_get_conv_factor_w2y():
    cfact = dsrs.get_conv_factor(frq.Freq(frq.WEEKLY),
                                 frq.Freq(frq.ANNUALLY))
    assert cfact == pytest.approx(1 / WEEKS_PER_YEAR, .01)


def test_get_conv_factor_y2d():
    cfact = dsrs.get_conv_factor(frq.Freq(frq.ANNUALLY),
                                 frq.Freq(frq.DAILY))
    assert cfact == pytest.approx(DAYS_PER_YEAR, .01)


def test_get_conv_factor_d2y():
    cfact = dsrs.get_conv_factor(frq.Freq(frq.DAILY),
                                 frq.Freq(frq.ANNUALLY))
    assert cfact == pytest.approx(1 / DAYS_PER_YEAR, .01)


def test_get_conv_factor_m2d():
    cfact = dsrs.get_conv_factor(frq.Freq(frq.MONTHLY),
                                 frq.Freq(frq.DAILY))
    assert cfact == pytest.approx(DAYS_PER_MONTH, .01)


def test_get_conv_factor_d2m():
    cfact = dsrs.get_conv_factor(frq.Freq(frq.DAILY),
                                 frq.Freq(frq.MONTHLY))
    assert cfact == pytest.approx(1 / DAYS_PER_MONTH, .01)


"""
OK, that's enough of that: if all of those conv_factor tests
above work, everything should be OK.
"""


def test_div_completed(new_dseries):
    """
    This function is called after the series has already been chopped up.
    So we're just going to pretend that this data came from a quarterly series,
    and see if we get the right values for each month.
    """
    rev_series = dsrs.div_completed(new_dseries, frq.MONTHLY,
                                    frq.Freq(frq.QUARTERLY))
    for i in range(len(dsrs.TEST_DATA_LIST)):
        assert rev_series.iloc[i] == pytest.approx(new_dseries[i] /
                                                   MONTHS_PER_QTR)


# @pytest.mark.skip('Cannot figure out how to make this pass!')
def test_div_partial(new_dseries):
    """
    This function is called after the series has already been chopped up.
    So we're just going to pretend that this data came from a quarterly series,
    and see if we get the right values for each month.
    We're going to check for a very rough approximation in the result, since
    pandas will move the dates in the data series around at its own whim.
    NB: If you change the values in the data set, you may have to change the
    tolerance in the pytest approximation!
    """
    test_date = dt.date(2020, 2, 27)
    rev_series = dsrs.div_partial(new_dseries, frq.MONTHLY,
                                  frq.Freq(frq.QUARTERLY),
                                  curr_date=test_date)
    rough_portion_through = 2 / 3  # We're about 2/3 of the way through the qtr
    rough_result_adj = (1 / MONTHS_PER_QTR) / rough_portion_through
    for i in range(len(dsrs.TEST_DATA_LIST)):
        assert rev_series.iloc[i] == pytest.approx(new_dseries[i] *
                                                   rough_result_adj, .1)
