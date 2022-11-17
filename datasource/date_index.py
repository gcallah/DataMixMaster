
"""
DateIndex wrapper around Pandas indices.
"""
import pandas as pd

import common.time_fmts as tfmt
import datasource.freq as frq


DEF_DATE_INDEX_NM = 'date'
MONTHLY = frq.MONTHLY

REQ_PARAMS = 3  # a pandas requirement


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
                                   freq=freq, periods=periods,
                                   name=name)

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
TEST_MIDYEAR_START_DATE = '2020-07-01'
TEST_MIDMONTH_START_DATE = '2020-01-15'
TEST_DFR_LEN = 2

TEST_DATE_INDEX = DateIndex(start=TEST_START_DATE, periods=TEST_DFR_LEN,
                            freq=MONTHLY)
TEST_MIDYEAR_DATE_INDEX = DateIndex(start=TEST_MIDYEAR_START_DATE,
                                    periods=TEST_DFR_LEN,
                                    freq=MONTHLY)
TEST_MIDMONTH_DATE_INDEX = DateIndex(start=TEST_MIDMONTH_START_DATE,
                                     periods=TEST_DFR_LEN,
                                     freq=MONTHLY)
TEST_DATE_INDEX3 = DateIndex(start=TEST_START_DATE, periods=3, freq=MONTHLY)
