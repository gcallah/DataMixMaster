
"""
DateIndex wrapper around Pandas indices.
"""
import pandas as pd

import datasource.stype as styp
import datasource.time_fmts as tfmt


DEF_DATE_INDEX_NM = 'Date'
MONTHLY = styp.MONTHLY


class DateIndex():
    """
    This class holds date indices, which, right now, happen
    to be pandas indices.
    """
    def __init__(self, dates=None, start=None, end=None, freq=None,
                 periods=None, name=DEF_DATE_INDEX_NM):
        if freq:
            if not styp.is_valid_stype(freq):
                raise ValueError(f'Bad stype sent to DateIndex: {freq}')
        self.freq = freq
        if start is not None and end is not None:
            if not start < end:
                raise ValueError('Start date must be before end date: '
                                 + f'{start=}, {end=}')
        print(f'{start=}, {end=}, {freq=}, {periods=}')
        self.index = pd.date_range(start=start, end=end,
                                   freq=freq, periods=periods,
                                   name=name)

    def __iter__(self):
        return iter(self.index)

    def set_name(self, name):
        self.index.name = name

    def get_index(self):
        """
        Ultimately, we'd like to NOT "emit" the index...
        but one step at a time!
        """
        return self.index

    def get_str_dates(self):
        date_fmt = tfmt.get_date_fmt(styp.SType(self.freq))
        return self.index.strftime(date_fmt).to_list()
