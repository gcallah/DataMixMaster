"""
DateIndex tests.
"""
import pytest

import datetime as dt
# for testing string dates:
from dateutil.parser import parse

import datasource.date_index as di

BAD_START = dt.datetime(2024, 1, 1)
END = dt.datetime(2020, 1, 1)


def test_len():
    assert len(di.TEST_DATE_INDEX) == di.TEST_DFR_LEN


def test_init_date_range():
    dindex = di.TEST_DATE_INDEX
    assert isinstance(dindex, di.DateIndex)


def test_bad_freq_init_date_range():
    with pytest.raises(ValueError):
        dindex = di.DateIndex(start=di.TEST_START_DATE, periods=3,
                              freq='A bad stype!')


def test_bad_dates_init_date_range():
    with pytest.raises(ValueError):
        dindex = di.DateIndex(start=BAD_START, end=END, freq= di.MONTHLY)

def test_get_str_dates():
    """
    Ensure our get_str_dates() method returns valid dates.
    """
    dindex = di.TEST_DATE_INDEX
    for sdate in dindex.get_str_dates():
        assert isinstance(parse(sdate), dt.datetime)
