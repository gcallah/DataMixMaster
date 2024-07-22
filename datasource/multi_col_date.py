
"""
This module will deal with dates that stretch across multiple columns, and
give us the ability to collapse such dates into a single column.
"""
import random  # for testing
import json

import pandas as pd

import backendcore.common.time_fmts as tfmt
from backendcore.common.time_fmts import DAY, MONTH, YEAR

MULTI_COL_DATE_PARTS = 'multi_col_date_parts'
COL_NM = 'col_nm'
FMT = 'fmt'
MIN_DATE_PARTS = 3

DATE_PART_SEP = '-'

VALID_DATE_PARTS = [DAY, MONTH, YEAR]
VALID_DATE_FMTS_FOR_DATE_PART = {
    DAY: ['%d', '%a', '%A'],
    MONTH: ['%b', '%B', '%m'],
    YEAR: ['%y', '%Y'],
}


def is_valid_date_part(date_part):
    return date_part in VALID_DATE_PARTS


def get_sample_date_part():
    return random.choice(VALID_DATE_PARTS)


def get_sample_date_fmt(date_part):
    return random.choice(VALID_DATE_FMTS_FOR_DATE_PART[date_part])


def is_valid_fmt_part(date_part, fmt):
    return fmt in VALID_DATE_FMTS_FOR_DATE_PART[date_part]


class ColDescr():
    """
    Class to handle column descriptions for MultiColDate.
    Checks if date part is OK, and whether format is appropriate for the date
    part in question.
    """
    @classmethod
    def from_json(cls, date_part, json_dict):
        return cls(date_part, json_dict[COL_NM], json_dict[FMT])

    def __init__(self, date_part: str, col_nm: str, fmt: str):
        self.col_nm = col_nm
        if not is_valid_date_part(date_part):
            raise ValueError(f'Bad date part: {date_part}')
        self.date_part = date_part
        if not is_valid_fmt_part(date_part, fmt):
            raise ValueError(f'Bad date {fmt=} for {date_part=}')
        self.fmt = fmt

    def __str__(self):
        return repr(self)

    def __repr__(self):
        return json.dumps(self.to_json(), indent=4)

    def get_col_details(self):
        return {COL_NM: self.col_nm, FMT: self.fmt}

    def get_date_part(self):
        return self.date_part

    def to_json(self):
        return {self.date_part: self.get_col_details()}


class MultiColDate():
    @classmethod
    def from_json(cls, json_dict):
        col_descrs = []
        for date_part in json_dict:
            col_descrs.append(ColDescr.from_json(date_part,
                                                 json_dict[date_part]))
        return cls(col_descrs)

    def __init__(self, col_descrs: list):
        # if we only have one col descriptor, it ain't a multi-col-date!
        if len(col_descrs) < MIN_DATE_PARTS:
            raise ValueError(f'Must have a least {MIN_DATE_PARTS} ColDescrs')
        for descr in col_descrs:
            if not isinstance(descr, ColDescr):
                raise TypeError(f'Bad type for col descr: {type(descr)}')
        self.date_parts = {}
        for col in col_descrs:
            self.date_parts[col.get_date_part()] = col.get_col_details()
        # for convenience we do these once:
        self.yr_col_nm = self.date_parts[YEAR][COL_NM]
        self.mon_col_nm = self.date_parts[MONTH][COL_NM]
        self.day_col_nm = self.date_parts[DAY][COL_NM]
        self.yr_fmt = self.date_parts[YEAR][FMT]
        self.mon_fmt = self.date_parts[MONTH][FMT]
        self.day_fmt = self.date_parts[DAY][FMT]

    def __str__(self):
        return repr(self)

    def __repr__(self):
        return json.dumps(self.to_json(), indent=4)

    def __iter__(self):
        return iter(self.date_parts)

    def __contains__(self, col_nm):
        """
        We're going to write contains to mean "contains col_nm"
        because that is what is most useful from outside the class.
        """
        for date_part in self.data_parts.values():
            col_details = date_part.get_col_details()
            if col_details[COL_NM] == col_nm:
                return True
        return False

    def get_col_names(self):
        return [self.yr_col_nm, self.mon_col_nm, self.day_col_nm]

    def norm_year(self, cols: dict):
        if self.yr_col_nm not in cols:
            raise ValueError(f'Year missing from {cols=}')
        # make sure it's a string:
        cols[self.yr_col_nm] = str(cols[self.yr_col_nm])
        # in case a 2-digit year snuck in, we add the or:
        if (self.yr_fmt == '%y' or len(cols[self.yr_col_nm]) <= 2):
            return tfmt.two_dig_yr_to_4(cols[self.yr_col_nm])
        else:
            return cols[self.yr_col_nm]

    def norm_month(self, cols: dict):
        if self.mon_col_nm not in cols:
            raise ValueError(f'Month missing from {cols=}')
        # make sure it's a string:
        cols[self.mon_col_nm] = str(cols[self.mon_col_nm])
        if self.mon_fmt == '%m':
            # in case we get '1' turn it to '01' etc.
            return tfmt.pad_num_str_month(cols[self.mon_col_nm])

    def norm_day(self, cols: dict):
        if self.day_col_nm not in cols:
            raise ValueError(f'day missing from {cols=}')
        # make sure it's a string:
        cols[self.day_col_nm] = str(cols[self.day_col_nm])
        if self.day_fmt == '%d':
            # in case we get '1' turn it to '01' etc.
            return tfmt.pad_num_str_day(cols[self.day_col_nm])

    def norm_cols(self, cols: dict):
        """
        Convert the data in the cols to our 'normal'
        (yyyy-mm-dd) format.
        `cols` should be a dict of the form {col_nm: col_val}
        For the moment, we will just program the format strings
        we have actually seen in practice! Add more as we find them!
        """
        norm_data = {}
        if YEAR in self.date_parts:
            norm_data[self.yr_col_nm] = self.norm_year(cols)
        if MONTH in self.date_parts:
            norm_data[self.mon_col_nm] = self.norm_month(cols)
        if DAY in self.date_parts:
            norm_data[self.day_col_nm] = self.norm_day(cols)
        return norm_data

    def cols_to_pd_date(self, norm_cols):
        """
        The columns are normalized, so now:
        """
        return self.multi_col_to_pd_date(norm_cols[self.yr_col_nm],
                                         norm_cols[self.mon_col_nm],
                                         norm_cols[self.day_col_nm])

    def multi_col_to_pd_date(self, year, mon, day):
        pd_date = pd.to_datetime(f'{year}-{mon}-{day}')
        return pd_date

    def to_json(self):
        json_ret = {MULTI_COL_DATE_PARTS: self.date_parts}
        return json_ret


TEST_DAY_COL_NM = 'day'
TEST_MON_COL_NM = 'month'
TEST_YR_COL_NM = 'year'
GOOD_DAY_COL_DESCR = ColDescr(DAY, TEST_DAY_COL_NM, '%d')
GOOD_MON_COL_DESCR = ColDescr(MONTH, TEST_MON_COL_NM, '%m')
GOOD_YR_COL_DESCR = ColDescr(YEAR, TEST_YR_COL_NM, '%Y')
GOOD_YR2_COL_DESCR = ColDescr(YEAR, TEST_YR_COL_NM, '%y')
GOOD_COL_LIST = [GOOD_DAY_COL_DESCR, GOOD_MON_COL_DESCR, GOOD_YR_COL_DESCR]
GOOD_COL_LIST2 = [GOOD_DAY_COL_DESCR, GOOD_MON_COL_DESCR, GOOD_YR2_COL_DESCR]

GOOD_MULTI_COL_DATE = MultiColDate(GOOD_COL_LIST)
GOOD_MULTI_COL_DATE2 = MultiColDate(GOOD_COL_LIST2)

GOOD_MULTI_COL_DATE_JSON = {DAY: {COL_NM: TEST_DAY_COL_NM, FMT: '%d'},
                            MONTH: {COL_NM: TEST_MON_COL_NM, FMT: '%m'},
                            YEAR: {COL_NM: TEST_YR_COL_NM, FMT: '%Y'}}


def main():
    mcdate = MultiColDate(GOOD_COL_LIST)
    print(mcdate.to_json())
    print(mcdate.multi_col_to_pd_date('2020', '01', '01'))


if __name__ == '__main__':
    main()
