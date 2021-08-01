# Copyright 2020 API MixMaster LLC. All rights reserved.
"""
This file is for setting the primary key for time series DataSets where the
primary key is distributed among two or more columns.
All references to DataFrames must be eliminated from this module!
"""
import pandas as pd
import time

from datetime import datetime

PK_TOKENS = 'pk_tokens'
COL = 'col'
FMT = 'fmt'
YEAR = 'year'
MONTH = 'month'
DAY = 'day'

FMT_DATE_PART = {
    '%Y': YEAR,
    '%y': YEAR,
    '%m': MONTH,
    '%B': MONTH,
    '%b': MONTH,
    '%d': DAY,
    '%j': DAY
}

ISO_DATE_FMT = '%Y-%m-%d'


def multi_col_date(api: dict, df: pd.DataFrame) -> pd.DataFrame:
    """
    Sets DataFrame index for Time Series DataSets where the index is spread
    over multiple columns.
    """
    pk_toks = api.get(PK_TOKENS)
    dt = pd.to_datetime(
        _dt_str(df, pk_toks),
        format=ISO_DATE_FMT
    )
    df = df.set_index(dt)
    return _drop_date_cols(pk_toks, df)


def _drop_date_cols(pk_toks: dict, df: pd.DataFrame) -> pd.DataFrame:
    """
    Drops columns that were used to build the primary key.
    """
    # temporarily, in order to avoid circular import:
    from source.data_set import PANDAS_COL_AXIS
    # ultimately, re-org code to avoid the above
    return df.drop([token[COL] for token in pk_toks], axis=PANDAS_COL_AXIS)


def _dt_str(df: pd.DataFrame, pk_toks: dict) -> str:
    """
    Extract a string column that will serve as the DataFrame's index.

    The tokens tell us where to find the date parts in the DataFrame.
    We return the column in the ISO standard format for datetimes.
    """
    date_parts = {}
    for pk_tok in pk_toks:
        for dp in _dps(pk_tok):
            date_parts[dp] = _extract_date_part(
                df, pk_tok[COL], pk_tok[FMT], dp
            )
    _set_defaults(date_parts)
    return date_parts[YEAR] + '-' + date_parts[MONTH] + '-' + date_parts[DAY]


def _dps(pk_tok) -> list:
    """
    Return list of date parts in this pk token.
    """
    return [FMT_DATE_PART[fmt] for fmt in FMT_DATE_PART if fmt in pk_tok[FMT]]


def _extract_date_part(df: pd.DataFrame,
                       col_nm: str,
                       fmt: str,
                       date_part: str):
    """
    Extract date part from DataFrame.
    """
    return df[col_nm].apply(
        lambda x: STRP[date_part](x, fmt)
    )


def _strpyear(x: str, fmt: str):
    """
    Get year from string.
    """
    return str(time.strptime(str(x), fmt).tm_year).zfill(4)


def _strpmonth(x: str, fmt: str):
    """
    Get month from string.
    """
    return str(time.strptime(str(x), fmt).tm_mon).zfill(2)


def _strpday(x: str, fmt: str):
    """
    Get day from string.
    """
    return str(time.strptime(str(x), fmt).tm_mday).zfill(2)


STRP = {
    YEAR: _strpyear,
    MONTH: _strpmonth,
    DAY: _strpday
}


def _set_defaults(date_parts: dict):
    """
    If a date part wasn't specified, use current datetime to set default.

    # todo: consider if using "now" for months, days, etc is appropriate
    """
    if YEAR not in date_parts:
        date_parts[YEAR] = str(datetime.today().year)
