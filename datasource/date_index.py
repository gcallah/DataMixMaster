
"""
DateIndex wrapper around Pandas indices.
"""
import pandas as pd

import backendcore.common.time_fmts as tfmt
import data.freq as frq


PD_DAY = 'd'

DEF_DATE_INDEX_NM = 'date'
MONTHLY = frq.MONTHLY

REQ_PARAMS = 3  # a pandas requirement


"""
Some functions manipulating date indices.
"""


def month_offset(from_day):
    return pd.to_timedelta(from_day, unit=PD_DAY)


def floor_month(index):
    """
    Adjust index dates back to the first of the month.
    """
    return index - month_offset(index.day - 1)


def floor_quarter(index):
    """
    Adjust index dates back to the first of the quarter.
    Exploring why this one is done differently!
    """
    index = index.to_period(f'{frq.QUARTERLY}')
    return index.to_timestamp()


def year_offset():
    return pd.tseries.offsets.YearBegin(1)


def floor_year(index):
    """
    Adjust index dates back to the first of the year.
    """
    return index - year_offset()


FLOOR_FUNCS = {
    'M': floor_month,
    'Q': floor_quarter,
    'Y': floor_year
}

NEW_FREQ = {
    '1M': '1ME',
    '1Q': '1QE',
    '1Y': '1YE',
}


def move_to_new_freq(old_freq):
    if old_freq in NEW_FREQ.keys():
        return NEW_FREQ[old_freq]
    else:
        return old_freq


def floor(index, freq: frq.Freq):
    """
    This changes a DataSeries's start date to the beginning
    of the new period. This might cause problems!

    For instance, the day does not matter for a Monthly dataset.
    But Pandas requires the year, month, and day to be specified.
    So for ease of joining two DataSets after transformation,
    we pick the first date we can without changing the important
    date parts. For example, if '2020-01-21' is in the index,
    it will be normalized to `2020-01-01'.
    """
    unit = freq.get_unit()
    if unit in FLOOR_FUNCS:
        return FLOOR_FUNCS[unit](index)
    else:
        raise ValueError(f'Invalid arg to floor(): {freq=}')


class DateIndex():
    """
    This class holds date indices, which, right now, happen
    to be pandas indices.
    """
    def __init__(self, start=None, end=None, freq=None,
                 periods=None, name=DEF_DATE_INDEX_NM):
        params = ((start is not None) + (end is not None)
                  + (freq is not None) + (periods is not None))
        if params != REQ_PARAMS:
            raise ValueError(f'{REQ_PARAMS} required for pandas; we got '
                             + f'{start=}; {end=}; {freq=}; {periods=}')
        if freq:
            if not frq.is_valid_freq(freq):
                raise ValueError(f'Bad freq sent to DateIndex: {freq}')
        self.freq = freq
        if start is not None and end is not None:
            if not start < end:
                raise ValueError('Start date must be before end date: '
                                 + f'{start=}, {end=}')
        self.index = pd.date_range(start=start, end=end,
                                   freq=move_to_new_freq(freq),
                                   periods=periods,
                                   name=name, inclusive='left')

    def __iter__(self):
        return iter(self.index)

    def __len__(self):
        return len(self.index)

    def set_name(self, name):
        self.index.name = name

    def get_pd_index(self):
        """
        Ultimately, we'd like to NOT "emit" the index...
        but one step at a time!
        """
        return self.index

    def get_str_dates(self):
        date_fmt = tfmt.get_date_fmt(frq.Freq(self.freq))
        return self.index.strftime(date_fmt).to_list()


TEST_START_DATE = '2020-01-01'
TEST_START_DATE_PLUS_2MON = '2020-03-01'
TEST_MIDYEAR_START_DATE = '2020-07-01'
TEST_MIDMONTH_START_DATE = '2020-01-15'
TEST_Q2_START_DATE = '2020-04-01'
TEST_MIDQTR2_START_DATE = '2020-05-15'
TEST_DFR_LEN = 2

TEST_DATE_INDEX = DateIndex(start=TEST_START_DATE, periods=TEST_DFR_LEN,
                            freq=MONTHLY)
TEST_QTR_DATE_INDEX = DateIndex(start=TEST_START_DATE,
                                periods=3,
                                freq=frq.QUARTERLY)
TEST_YEAR_DATE_INDEX = DateIndex(start=TEST_START_DATE,
                                 periods=3,
                                 freq=frq.ANNUALLY)
TEST_MIDYEAR_DATE_INDEX = DateIndex(start=TEST_MIDYEAR_START_DATE,
                                    periods=TEST_DFR_LEN,
                                    freq=MONTHLY)
TEST_MIDMONTH_DATE_INDEX = DateIndex(start=TEST_MIDMONTH_START_DATE,
                                     periods=TEST_DFR_LEN,
                                     freq=MONTHLY)
TEST_MIDQTR2_DATE_INDEX = DateIndex(start=TEST_MIDQTR2_START_DATE,
                                    periods=TEST_DFR_LEN,
                                    freq=frq.QUARTERLY)
TEST_DATE_INDEX3 = DateIndex(start=TEST_START_DATE, periods=3, freq=MONTHLY)
