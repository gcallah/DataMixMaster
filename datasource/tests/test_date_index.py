"""
DateIndex tests.
"""
import pytest

import datetime as dt

import common.time_fmts as tfmt

import datasource.date_index as di

START = dt.datetime(2020, 1, 1)
BAD_START = dt.datetime(2024, 1, 1)
END = dt.datetime(2022, 1, 1)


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
