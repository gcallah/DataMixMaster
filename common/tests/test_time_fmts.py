"""
Copyright 2021 API MixMaster LLC. All rights reserved.

Test module for time_fmts.py.
"""
import unittest.mock as mock
import datetime as dt
from random import choice

import pytest

import common.time_fmts as tfmt

TEST_RUNS = 20
BIG_ENOUGH = 2

RAND_CHARS = ['a', 'v', '4', 'y', 'D', '#', '!', '0', 'W', 'A', 'm', '@', '3']
ABS_ERROR_TOL = 1


def test_two_dig_yr_to_4():
    """
    Should take '99' -> '1999' and '02' -> 2002, etc.
    xx <= current + 1 do '20xx'
    xx > current + 1 do '19xx'
    As written, these tests will fail about 80 years from now!
    """
    assert tfmt.two_dig_yr_to_4('99') == '1999'  # tonight we're gonna party like it's...
    assert tfmt.two_dig_yr_to_4('01') == '2001'


def test_get_unit():
    assert tfmt.get_unit('7D') == 'D'
    assert tfmt.get_unit('3M') == 'M'


def test_get_freq():
    assert tfmt.get_freq('7D') == 7
    assert tfmt.get_freq('3M') == 3


@mock.patch('common.time_fmts.now')
def test_beg_current_period(mock_now):
    """
    Test that we can get the beginning of the current period.
    """
    today = dt.date.today()
    mock_now.return_value = dt.datetime(today.year, 6, 1)
    beg_year = dt.datetime(2021, 1, 1)
    assert tfmt.beg_period('Y', 1) == beg_year


def test_period_conv_factor():
    """
    Test the period conversion factor function.
    """
    year_to_day = tfmt.period_conv_factor(tfmt.DAY, 1, tfmt.YEAR, 1)
    day_to_year = tfmt.period_conv_factor(tfmt.YEAR, 1, tfmt.DAY, 1)
    assert year_to_day != 1
    assert year_to_day * day_to_year == 1


@mock.patch('common.time_fmts.now')
def test_pcnt_through_period(mock_now):
    today = dt.date.today()
    mock_now.return_value = dt.datetime(today.year, 6, 1)
    assert 6/12 == pytest.approx(tfmt.pcnt_through_period('Y', 1),
                                 ABS_ERROR_TOL)
    mock_now.return_value = dt.datetime(today.year, today.month, 10)
    assert 10/30 == pytest.approx(tfmt.pcnt_through_period('M', 1),
                                  ABS_ERROR_TOL)


def test_period_seconds():
    assert (tfmt.period_seconds(tfmt.MONTH, 1)
            > tfmt.period_seconds(tfmt.DAY, 1))
    assert (tfmt.period_seconds(tfmt.WEEK, 1)
            < tfmt.period_seconds(tfmt.YEAR, 1))
    assert (tfmt.period_seconds(tfmt.WEEK, 8)
            > tfmt.period_seconds(tfmt.MONTH, 1))
    assert (tfmt.period_seconds(tfmt.QUARTER, 1)
            < tfmt.period_seconds(tfmt.MONTH, 6))


def test_freq_diff_pos():
    """
    Longer per 1 than 2 should return > 0.
    """
    assert tfmt.freq_diff(tfmt.MONTH, 1, tfmt.DAY, 1) > 0
    assert tfmt.freq_diff(tfmt.QUARTER, 1, tfmt.WEEK, 1) > 0


def test_freq_diff_neg():
    """
    Shorter per 1 than 2 should return < 0.
    """
    assert tfmt.freq_diff(tfmt.WEEK, 1, tfmt.YEAR, 1) < 0
    assert tfmt.freq_diff(tfmt.MONTH, 1, tfmt.QUARTER, 1) < 0


def test_freq_diff_eq():
    """
    Equal per 1 to 2 should return 0.
    """
    assert tfmt.freq_diff(tfmt.WEEK, 1, tfmt.DAY, 7) == 0
    assert tfmt.freq_diff(tfmt.MONTH, 3, tfmt.QUARTER, 1) == 0


def test_good_date_code():
    for valid_char in tfmt.VALID_PERIODS:
        good_code = ''
        for i in range(tfmt.UNIT_LOC + BIG_ENOUGH):
            if i == tfmt.UNIT_LOC:
                next_char = valid_char
            else:
                next_char = choice(RAND_CHARS)
            good_code += next_char
        fmt = tfmt.get_date_fmt(good_code)
        assert isinstance(fmt, str)
        # Python format strings must start with %
        assert fmt[0] == '%'


def test_bad_date_code():
    for i in range(TEST_RUNS):
        bad_code = ''
        for rand_char in RAND_CHARS:
            while len(bad_code) < tfmt.UNIT_LOC + BIG_ENOUGH:
                next_char = choice(RAND_CHARS)
                if next_char in tfmt.VALID_PERIODS:
                    continue
                bad_code += next_char
            print(f"{bad_code=}")
            assert tfmt.get_date_fmt(bad_code) is None


def test_day_of_week_origin():
    date = tfmt.day_of_week_origin(weekday='Monday', ref_date='2021-08-04')
    assert date == '2021-08-09'


def test_is_isodate():
    """
    Test that we can determine if a string is an ISO-formatted date.
    """
    # test good date
    assert tfmt.is_isodate('1992-01-01')
    # test not at all date
    assert not tfmt.is_isodate('hello')
    # test input a 13th month
    assert not tfmt.is_isodate('1992-13-01')
    # test input a 13th month
    assert not tfmt.is_isodate('1992-01-32')
