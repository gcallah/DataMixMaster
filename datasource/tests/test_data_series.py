
"""
Test for data_series.py
"""
import pytest

import pandas as pd

import datasource.col as col
import datasource.data_series as dsrs
import datasource.time_fmts as tfmt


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


def test_normalize_years():
    dsers = dsrs.make_test_dsers(['2000', '2001', '2002'])
    dsers.normalize_years()
    dsers_values = dsers.get_values()
    assert '2000' in dsers_values


def test_normalize_years_value_error():
    dsers = dsrs.make_test_dsers(['These', "aren't", 'years.'])
    with pytest.raises(ValueError):
        dsers.normalize_years()


def test_is_year_normalized():
    dsers = dsrs.make_test_dsers(['2000', '2001', '2002'])
    assert dsers.is_year_normalized()


def test_is_year_normalized_not_year():
    dsers = dsrs.make_test_dsers(["These", "aren't", "years"])
    assert not dsers.is_year_normalized()


def test_is_year_normalized_not_padded_enough():
    dsers = dsrs.make_test_dsers(['354'])
    assert not dsers.is_year_normalized()


def test_is_month_normalized():
    dsers = dsrs.make_test_dsers(['01', '02', '03'])
    assert dsers.is_month_normalized()


def test_is_month_normalized_not_month():
    dsers = dsrs.make_test_dsers(["These", "aren't", "months"])
    assert not dsers.is_month_normalized()


def test_is_month_normalized_not_padded_enough():
    dsers = dsrs.make_test_dsers(['1'])
    assert not dsers.is_month_normalized()


def test_is_day_normalized():
    dsers = dsrs.make_test_dsers(['01', '02', '03'])
    assert dsers.is_day_normalized()


def test_is_day_normalized_not_day():
    dsers = dsrs.make_test_dsers(["These", "aren't", "days"])
    assert not dsers.is_day_normalized()


def test_is_day_normalized_not_padded_enough():
    dsers = dsrs.make_test_dsers(['1'])
    assert not dsers.is_day_normalized()


def test_normalize_months_long_names():
    dsers = dsrs.make_test_dsers(['January', 'February', 'March'])
    dsers.normalize_months()
    dsers_values = dsers.get_values()
    assert '01' in dsers_values


def test_normalize_months_digits():
    dsers = dsrs.make_test_dsers(['1', '2', '3'])
    dsers.normalize_months()
    dsers_values = dsers.get_values()
    assert '01' in dsers_values


def test_normalize_months_value_error():
    dsers = dsrs.make_test_dsers(['These', "are't", 'months.'])
    with pytest.raises(ValueError):
        dsers.normalize_months()


def test_normalize_days():
    dsers = dsrs.make_test_dsers(['1', '2', '3'])
    dsers.normalize_days()
    dsers_values = dsers.get_values()
    assert '01' in dsers_values


def test_normalize_days_value_error():
    dsers = dsrs.make_test_dsers(['These', "aren't", 'days.'])
    with pytest.raises(ValueError):
        dsers.normalize_days()


def test_make_test_dseries():
    assert isinstance(dsrs.make_test_dsers([1,2,3]), dsrs.DataSeries)


def test_iter():
    input_data = ['a','b','c']
    dsers = dsrs.make_test_dsers(input_data)
    iter_result = [x for x in iter(dsers)]
    assert iter_result == input_data
