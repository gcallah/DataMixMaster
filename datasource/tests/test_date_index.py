"""
DateIndex tests.
"""
import pytest

import datetime as dt
# for testing string dates:
from dateutil.parser import parse

import datasource.date_index as di

START = dt.datetime(2000, 1, 1)
END = dt.datetime(2022, 1, 1)
BAD_START = dt.datetime(2024, 1, 1)


def test_init_date_range():
    dindex = di.DateIndex(start=START, end=END, freq=di.MONTHLY)
    assert isinstance(dindex, di.DateIndex)


def test_bad_freq_init_date_range():
    with pytest.raises(ValueError):
        dindex = di.DateIndex(start=START, end=END,
                              freq='A bad stype!')


def test_bad_dates_init_date_range():
    with pytest.raises(ValueError):
        dindex = di.DateIndex(start=BAD_START, end=END,
                          freq= di.MONTHLY)

def test_get_str_dates():
    """
    Ensure our get_str_dates() method returns valid dates.
    """
    dindex = di.DateIndex(start=START, end=END, freq=di.MONTHLY)
    for sdate in dindex.get_str_dates():
        assert isinstance(parse(sdate), dt.datetime)
