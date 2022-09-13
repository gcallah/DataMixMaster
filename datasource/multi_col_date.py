
"""
This module will deal with dates that stretch across multiple columns, and
give us the ability to collapse such dates into a single column.
"""
import random  # for testing
import json

from time_fmts import DAY, MONTH, YEAR

COL_NM = 'col_nm'
FMT = 'fmt'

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

    def to_json(self):
        return {self.date_part: {COL_NM: self.col_nm, FMT: self.fmt}}


class MultiColDate():
    def __init__(self, col_descrs: list):
        # if we only have one col descriptor, it ain't a multi-col-date!
        if len(col_descrs) < 2:
            raise ValueError('Must have a least two ColDescrs')
        for descr in col_descrs:
            if not isinstance(descr, ColDescr):
                raise TypeError(f'Bad type for col descr: {type(descr)}')
        self.col_descrs = col_descrs

    def __str__(self):
        return repr(self)

    def __repr__(self):
        return json.dumps(self.to_json(), indent=4)

    def to_json(self):
        json_ret = []
        for col in self.col_descrs:
            json_ret.append(col.to_json())
        return json_ret
