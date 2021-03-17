# Copyright © 2020 API MixMaster LLC. All rights reserved.
"""
This file is for setting the primary key for time series DataSets where the
primary key is distributed among two or more columns.
"""
import pandas as pd

from datetime import datetime

PK_TOKENS = 'pk_tokens'
COL = 'col'
FMT = 'fmt'
YEAR = 'year'
MONTH = 'month'
DAY = 'day'
DEFAULT_YEAR = str(datetime.today().year)

FMT_DATE_PART = {
    "%Y": YEAR,
    "%m": MONTH,
    "%d": DAY
}


def multi_col_date(api: dict, df: pd.DataFrame) -> pd.DataFrame:
    """
    Sets DataFrame index for Time Series DataSets where the index is spread
    over multiple columns.
    """
    tokens = api.get(PK_TOKENS)
    dt = pd.to_datetime(
        _dt_str(df, tokens),
        format='%Y-%m-%d'
    )
    return df.set_index(dt)


def _dt_str(df: pd.DataFrame, tokens: dict) -> str:
    """
    Extract a string column that will serve as the DataFrame's index.

    The tokens tell us where to find the date parts in the DataFrame.
    We return the column in the ISO standard format for datetimes.
    """
    date_parts = {}
    for token in tokens:
        _extract_date_parts(df, token, date_parts)
    return date_parts[YEAR] + '-' + date_parts[MONTH] + '-' + date_parts[DAY]


def _extract_date_parts(df: pd.DataFrame, token: dict, date_parts: dict):
    date_part = FMT_DATE_PART[token[FMT]]
    date_parts[date_part] = df[token[COL]].apply(str)
