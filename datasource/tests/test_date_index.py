"""
DateIndex tests.
"""
from copy import deepcopy

import pytest

import datetime as dt

import backendcore.common.time_fmts as tfmt

import datasource.date_index as di

START = dt.datetime(2020, 1, 1)
BAD_START = dt.datetime(2024, 1, 1)
END = dt.datetime(2022, 1, 1)


def get_pd_index_copy(date_index):
    return deepcopy(date_index.get_pd_index())


def test_floor_month():
    index = get_pd_index_copy(di.TEST_MIDMONTH_DATE_INDEX)
    assert di.TEST_START_DATE not in str(index[0])
    index = di.floor_month(index)
    assert di.TEST_START_DATE in str(index[0])


def test_floor_quarter1():
    """
    Since the start of a year is also the start of a quarter, we'll
    use that for our first test.
    """
    index = get_pd_index_copy(di.TEST_MIDMONTH_DATE_INDEX)
    assert di.TEST_START_DATE not in str(index[0])
    index = di.floor_quarter(index)
    assert di.TEST_START_DATE in str(index[0])


def test_floor_quarter2():
    """
    Since the start of a year is also the start of a quarter, we'll
    use that for our first test.
    """
    index = get_pd_index_copy(di.TEST_MIDQTR2_DATE_INDEX)
    assert di.TEST_Q2_START_DATE not in str(index[0])
    index = di.floor_quarter(index)
    assert di.TEST_Q2_START_DATE in str(index[0])


def test_floor_year():
    index = get_pd_index_copy(di.TEST_MIDYEAR_DATE_INDEX)
    assert di.TEST_START_DATE not in str(index[0])
    index = di.floor_year(index)
    assert di.TEST_START_DATE in str(index[0])


def test_len():
    assert len(di.TEST_DATE_INDEX) == di.TEST_DFR_LEN


def test_init_date_index_bad_param_count():
    """
    Make sure we error out on 0, 1, 2, and 4 of the date params passed.
    """
    with pytest.raises(ValueError):
        di.DateIndex(start=None, end=None, freq=None, periods=None)
    with pytest.raises(ValueError):
        di.DateIndex(start=START, end=None, freq=None, periods=None)
    with pytest.raises(ValueError):
        di.DateIndex(start=START, end=END, freq=None, periods=None)
    with pytest.raises(ValueError):
        di.DateIndex(start=START, end=END, freq='1M', periods=4)


def test_init_date_index():
    assert isinstance(di.DateIndex(start=START, end=END, freq='1M'), di.DateIndex)


def test_bad_freq_init_date_range():
    with pytest.raises(ValueError):
        dindex = di.DateIndex(start=START, periods=3, freq='A bad stype!')


def test_bad_dates_init_date_range():
    with pytest.raises(ValueError):
        dindex = di.DateIndex(start=BAD_START, end=END, freq=di.MONTHLY)


def test_get_str_dates():
    """
    Ensure our get_str_dates() method returns valid dates.
    """
    dindex = di.TEST_DATE_INDEX
    for sdate in dindex.get_str_dates():
        assert tfmt.is_valid_date(sdate)
