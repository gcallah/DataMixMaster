"""
Copyright 2021 API MixMaster LLC. All rights reserved.
Date and time formatting.
"""
import time  # don't we wish we could!
import datetime as dt
# for validating string dates:
from dateutil.parser import parse

import numpy as np

import common.params as prms

SECOND = 'S'
MINUTE = 'Min'
HOUR = 'H'
DAY = 'D'
WEEK = 'W'
MONTH = 'M'
BEG_MONTH = 'MS'
END_MONTH = 'M'
QUARTER = 'Q'
YEAR = 'Y'
ANNUAL = 'A'
BEG_YEAR = 'YS'
END_YEAR = 'Y'

# this is awkward but an improvement on using raw constants;
# the string will be like '7D' or '3M'
FREQ_LOC = 0
UNIT_LOC = 1

# VALID_PERIODS is used for testing:
VALID_PERIODS = [DAY, WEEK, MONTH, QUARTER, YEAR]

# an initial cut at providing a variety of date formats:
DAY_MON_YEAR4 = '%d/%m/%Y'
DAY_MON_YEAR2 = '%d/%m/%y'
MON_DAY_YEAR4 = '%m/%d/%Y'
MON_DAY_YEAR2 = '%m/%d/%y'
YEAR4_MON_DAY = '%Y-%m-%d'
YEAR2_MON_DAY = '%y-%m-%d'
YEAR4_MON = '%Y-%m'
YEAR2_MON = '%y-%m'
YEAR4_ONLY = '%Y'
YEAR2_ONLY = '%y'
NP_FULL_DATE_FMT = 'D'

TYPE_TO_DATE_FORMAT = {
    DAY: YEAR4_MON_DAY,
    WEEK: YEAR4_MON_DAY,
    MONTH: YEAR4_MON,
    QUARTER: YEAR4_MON,
    YEAR: YEAR4_ONLY,
}

MONTHS_PER_QTR = 3
MONTHS_PER_YEAR = 12
# These next two are good approximations.
DAYS_PER_YEAR = 365.25
WEEKS_PER_YEAR = 52.18

MINS = 60
HRS = MINS * 60
DAYS = HRS * 24
WEEKS = DAYS * 7
DAYS_PER_MONTH = DAYS_PER_YEAR / MONTHS_PER_YEAR
MONS = int(DAYS * DAYS_PER_MONTH)
QTRS = MONS * MONTHS_PER_QTR
YRS = DAYS * 365

LONGEST_PERIOD = 365  # the longest # days we deal with in a period

PERIOD_SECS = {
     SECOND: 1,
     MINUTE: MINS,
     HOUR: HRS,
     DAY: DAYS,
     WEEK: WEEKS,
     END_MONTH: MONS,
     QUARTER: QTRS,
     END_YEAR: YRS
}

MAX_NUM_DAYS = 31
NUM_MONTHS = 12

DESIRED_YR_LEN = 4
DESIRED_MON_LEN = 2
DESIRED_DAY_LEN = 2

FUTURE_DATA_YRS = 1  # just a guess! adjust based on data.


DATE_FMT_MAP = {
    YEAR4_MON_DAY: '4 digit year-month number-day number',
    YEAR2_MON_DAY: '2 digit year-month number-day number',
    YEAR4_MON: '4 digit year-month number',
    YEAR2_MON: '2 digit year-month number',
    YEAR4_ONLY: '4 digit year',
    YEAR2_ONLY: '2 digit year',
    DAY_MON_YEAR4: 'day number/month number/4 digit year',
    DAY_MON_YEAR2: 'day number/month number/2 digit year',
    MON_DAY_YEAR4: 'month number/day number/4 digit year',
    MON_DAY_YEAR2: 'month number/day number/2 digit year',
}


def is_valid_date(date_str):
    try:
        parse(date_str)
    except ValueError:
        return False
    return True


def is_valid_date_fmt(fmt):
    return fmt in DATE_FMT_MAP


def get_date_fmt_map():
    return DATE_FMT_MAP


def date(year: int, month: int, day: int) -> dt.datetime:
    return dt.datetime(year, month, day)


def now() -> dt.datetime:
    return dt.datetime.utcnow()


def two_dig_yr_to_4(yr2: str) -> str:
    """
    Decide what 4 digit year should correspond to a 2-digit year.
    xx <= current + N do '20xx'
    xx > current + N do '19xx'
    We judge it slighlty more likely we get 2022
    data in 2021 than 1922 data... can adjust N as
    we find misguesses.
    This code only has a 79-year lifespan!
    """
    last2 = int(yr2)
    cutoff_yr = (now().year + FUTURE_DATA_YRS) % 100
    if last2 > cutoff_yr:
        return '19' + str(last2)
    else:
        # zfill() in case last2 < 10
        return '20' + str(last2).zfill(2)


def period_conv_factor(old_unit: str,
                       old_freq: int,
                       new_unit: str,
                       new_freq: int):
    """
    Factor used to proportionally convert values from one time period to
    another.
    """
    np_sec = period_seconds(new_unit, new_freq)
    op_sec = period_seconds(old_unit, old_freq)
    return np_sec / op_sec


def pcnt_through_period(unit: str,
                        freq: int):
    """
    Returns the percent "now" is through the time period.

    For example, if "now" is halfway through the year, return 0.5.

    Currently applies only to units "Y", "M" and "D".
    TODO: raise a "Not Implemented" exception when the unit code does not apply
    """
    secs = (now() - beg_period(unit, freq)).total_seconds()
    return secs / period_seconds(unit, freq)


def period_seconds(unit: str, freq: int) -> int:
    return freq * PERIOD_SECS[unit]


def freq_diff(unit1: str, freq1: int, unit2: str, freq2: int) -> int:
    """
    Returns
    -------
    int
        positive if period 1 is longer than period 2
        negative if period 1 is shorter than period 2
        0 if they are of equal
    """
    return period_seconds(unit1, freq1) - period_seconds(unit2, freq2)


def fmt_dt(d: dt.datetime, fmt: str):
    return d.strftime(fmt)


def get_date_fmt(stype):
    """
    Post-condition: return will be a valid Python format string,
        or None if date_code is not valid.
    """
    return TYPE_TO_DATE_FORMAT.get(stype.get_unit(), None)


def get_today():
    return dt.date.today().strftime(prms.STD_DATE_FORMAT)


def month2qtr(month: int):
    return ((month - 1) // MONTHS_PER_QTR) + 1


def qtr2beg_month(qtr: int):
    return ((qtr - 1) * MONTHS_PER_QTR) + 1


def month2qtr_beg_month(month: int):
    return qtr2beg_month(month2qtr(month))


def beg_period(
        unit: str,
        freq: int,
        date=None
) -> dt.datetime:
    """
    Return the date beginning the period that "date" belongs to.

    For example, If the period is "1M" and today is Feb 27th 2020, we return
    the date for Feb 1st, 2020

    `freq` looks like a useless parameter here!
    """
    if not date:
        date = now().today()
    if unit == YEAR:
        beg = dt.datetime(date.year, 1, 1)
    elif unit == QUARTER:
        month = month2qtr_beg_month(date.month)
        beg = dt.datetime(date.year, month, 1)
    elif unit == MONTH:
        beg = dt.datetime(date.year, date.month, 1)
    elif (unit == DAY) or (unit == WEEK):
        beg = dt.datetime(date.year, date.month, date.day)
    else:
        raise ValueError(f'Bad unit for beg_period: {unit=}')
    return beg


DOW_TO_ISO_CODE = {
    'monday': 1,
    'tuesday': 2,
    'wednesday': 3,
    'thursday': 4,
    'friday': 5,
    'saturday': 6,
    'sunday': 7
}


def day_of_week_origin(weekday: str, ref_date: str) -> str:
    """
    Find the next date after the reference date that falls on the specified
    weekday.

    Parameters
    ----------
    weekday: str
      The non-abbreviated name of the weekday (e.g. "Monday", "Tuesday", etc)
      Title, lower, and upper cases are all accepted.
    ref_date: str
      Expected format is YYYY-MM-DD.
    """
    weekday_code = DOW_TO_ISO_CODE[weekday.lower()]
    ref_date = dt.datetime.strptime(ref_date, YEAR4_MON_DAY).date()
    while ref_date.isoweekday() != weekday_code:
        ref_date += dt.timedelta(days=1)
    return str(ref_date)


def is_weekly(unit: str, freq: int) -> bool:
    return f'{freq}{unit}' == f'7{DAY}'


def dow_diff(date1, date2):
    """
    Returns the number of days between two dates, modulo the seven day week.
    """
    return _dow_num(date2) - _dow_num(date1)


def _dow_num(date_str):
    """
    Returns an integer. Monday is 1. Sunday is 7.
    """
    return dt.datetime.strptime(date_str, YEAR4_MON_DAY).isoweekday()


def np_dt_to_str(dt: np.datetime64):
    """
    Casts a numpy datetime to a ISO formated date string: YYYY-MM-DD.
    """
    return str(np.datetime_as_string(dt, NP_FULL_DATE_FMT))


def is_isodate(s: str):
    """
    Tests that the given string matches the iso date pattern YYYY-MM-DD.
    """
    try:
        dt.datetime.strptime(s, YEAR4_MON_DAY)
        return True
    except ValueError:
        return False


def stripyear(date: str, fmt: str):
    """
    Get year from string.
    """
    return str(time.strptime(str(date), fmt).tm_year).zfill(DESIRED_YR_LEN)


def stripmonth(date: str, fmt: str):
    """
    Get month from string.
    """
    return str(time.strptime(str(date), fmt).tm_mon).zfill(DESIRED_MON_LEN)


def stripday(date: str, fmt: str):
    """
    Get day from string.
    """
    return str(time.strptime(str(date), fmt).tm_mday).zfill(DESIRED_DAY_LEN)


def is_valid_num_str_year(year_str: str) -> bool:
    try:
        int_year = int(year_str)
    except ValueError:
        return False
    return is_valid_year(int_year)


def is_valid_year(int_year):
    return isinstance(int_year, int)


def month_name_to_num_str(month_nm: str) -> str:
    try:
        month_num = str(dt.datetime.strptime(month_nm, '%B').month)
    except Exception:
        raise ValueError(f'Bad arg to month_name_to_num_str: {month_nm=}')
    return month_num.zfill(DESIRED_MON_LEN)


def pad_num_str_month(month_str: str) -> str:
    if is_valid_num_str_month(month_str):
        return month_str.zfill(DESIRED_MON_LEN)
    else:
        raise ValueError(f'Bad arg to pad_num_str_month: {month_str=}')


def is_valid_month(month_num: int) -> bool:
    return month_num > 0 and month_num <= NUM_MONTHS


def is_valid_num_str_month(month_str: str) -> bool:
    try:
        int_month = int(month_str)
    except ValueError:
        return False
    return is_valid_month(int_month)


def int_month_to_num_str(month_num: int) -> str:
    """
    Converts an int month number to a numeric string
    """
    if not is_valid_month(month_num):
        raise ValueError(f'Bad arg to int_month_to_str_num: {month_num=}')
    return str(month_num).zfill(DESIRED_MON_LEN)


def pad_num_str_day(day_num: str) -> str:
    if is_valid_num_str_day(day_num):
        return day_num.zfill(DESIRED_DAY_LEN)
    else:
        raise ValueError(f'Bad arg to pad_num_str_day: {day_num=}')


def is_valid_day(day_num: int) -> bool:
    return day_num > 0 and day_num <= MAX_NUM_DAYS


def is_valid_num_str_day(day_str) -> bool:
    try:
        int_day = int(day_str)
    except ValueError:
        return False
    return is_valid_day(int_day)
