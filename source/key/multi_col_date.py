# Copyright © 2020 API MixMaster LLC. All rights reserved.
"""
This file is for setting the primary key for time series DataSets where the
primary key is distributed among two or more columns.
"""
import pandas as pd

from source.common import STYPE

PK_TOKENS = 'pk_tokens'
COL = 'col'
FMT = 'fmt'
YEAR = 'year'
MONTH = 'month'
DAY = 'day'


def multi_col_date(api: dict, df: pd.DataFrame) -> pd.DataFrame:
    """
    Sets DataFrame index for Time Series DataSets where the index is spread
    over multiple columns.
    """
    tokens = api.get(PK_TOKENS)

    year = df[tokens[YEAR][COL]].apply(str)
    month = df[tokens[MONTH][COL]].apply(str)
    day = df[tokens[DAY][COL]].apply(str)

    datetime = year + '-' + month + '-' + day

    datetime = pd.to_datetime(
        datetime,
        format=f'{tokens[YEAR][FMT]}-{tokens[MONTH][FMT]}-{tokens[DAY][FMT]}'
    )
    return df.set_index(datetime).to_period(api.get(STYPE))
