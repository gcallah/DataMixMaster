
"""
Starting to encapsulate Pandas DataFrames in this module.
"""

from datetime import datetime
import time

import pandas as pd

import datasource.stype as styp
import datasource.dtype as dtyp
import datasource.primary_key as pk
import datasource.time_fmts as tfmt

import report.discover_key as dkey

# Pandas constants:
PANDAS_IDX_AXIS = 0
PANDAS_COL_AXIS = 1

# constants dealing with keys:
KEY_TYPE = pk.KEY_TYPE
DISCOVER = pk.DISCOVER
BY_COL_NM = pk.BY_COL_NM
MULTI_COL_DATETIME = pk.MULTI_COL_DATETIME
NO_OP = pk.NO_OP
DEF_KEY_TYPE = pk.DEF_KEY_TYPE
PK_FMT = 'pk_fmt'

DTYPE = dtyp.DTYPE
STYPE = styp.STYPE


def add_cols(cols_to_add: dict, df: pd.DataFrame):
    """
    Add user-specified columns to the DataFrame.
    `label` is a string that will be the col value throughout.
    """
    for col_nm, label in cols_to_add.items():
        df[col_nm] = label
    return df


def make_pk(metadata: dict, df: pd.DataFrame) -> pd.DataFrame:
    """
    Finds and creates a DataFrame's index from a DataFrame's columns.
    """
    key_type = metadata.get(KEY_TYPE, DEF_KEY_TYPE)
    ms = _KEY_TYPE_METHODS[key_type]
    for m in ms:
        df = m(metadata, df)
    return df


def _by_column_name(metadata: dict, df: pd.DataFrame) -> pd.DataFrame:
    return pk.pk_by_col_nm(col_nm=metadata.get('pk_nm'), df=df)


def _multi_col_datetime(metadata: dict, df: pd.DataFrame) -> pd.DataFrame:
    return multi_col_date(
        metadata=metadata,
        df=df
    )


def _format(metadata: dict, df: pd.DataFrame) -> pd.DataFrame:
    """
    We rename the primary key to a common name to easily
    merge DataFrames later on.
    """
    common_pk_nm = pk.get_common_pk_nm(metadata.get(DTYPE),
                                       metadata.get(STYPE))
    df.index = df.index.rename(common_pk_nm)
    _type_index(metadata.get(DTYPE),
                metadata.get(STYPE),
                df,
                metadata.get(PK_FMT))
    return df


def _type_index(dtype, stype_str, df, pk_fmt):
    """
    Type-casts DataFrame index.
    """
    if dtype == dtyp.TIME_SERIES:
        df.index = pd.to_datetime(df.index, format=pk_fmt)
        fmt = tfmt.get_date_fmt(styp.SType(stype_str))
        df.index = df.index.strftime(fmt)
        df.index = pd.to_datetime(df.index)
    return df


def _sort_df_idx(_: dict, df: pd.DataFrame):
    """
    Sorts DataFrame index.
    """
    return df.sort_index()


_KEY_TYPE_METHODS = {
    DISCOVER: [dkey.discover, _format, _sort_df_idx],
    BY_COL_NM: [_by_column_name, _format, _sort_df_idx],
    MULTI_COL_DATETIME: [_multi_col_datetime, _format, _sort_df_idx],
    NO_OP: []
}


PK_TOKENS = 'pk_tokens'
COL = 'col'
FMT = 'fmt'
Y = 'year'
M = 'month'
D = 'day'

FMT_DATE_PART = {
    '%Y': Y,
    '%y': Y,
    '%m': M,
    '%B': M,
    '%b': M,
    '%d': D,
    '%j': D
}

ISO_DATE_FMT = '%Y-%m-%d'


def multi_col_date(metadata: dict, df: pd.DataFrame) -> pd.DataFrame:
    """
    Sets DataFrame index for Time Series DataSets where the index is spread
    over multiple columns.
    """
    pk_toks = metadata.get(PK_TOKENS)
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
    return date_parts[Y] + '-' + date_parts[M] + '-' + date_parts[D]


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


def _stripyear(x: str, fmt: str):
    """
    Get year from string.
    """
    return str(time.strptime(str(x), fmt).tm_year).zfill(4)


def _stripmonth(x: str, fmt: str):
    """
    Get month from string.
    """
    return str(time.strptime(str(x), fmt).tm_mon).zfill(2)


def _stripday(x: str, fmt: str):
    """
    Get day from string.
    """
    return str(time.strptime(str(x), fmt).tm_mday).zfill(2)


STRP = {
    Y: _stripyear,
    M: _stripmonth,
    D: _stripday
}


def _set_defaults(date_parts: dict):
    """
    If a date part wasn't specified, use current datetime to set default.

    # todo: consider if using "now" for months, days, etc is appropriate
    """
    if Y not in date_parts:
        date_parts[Y] = str(datetime.today().year)


TEST_COL_NM = 'a'

TEST_DF = pd.DataFrame(columns=[TEST_COL_NM],
                       data=[1, 2],
                       index=pd.date_range('2020-01-01',
                                           periods=2, freq=styp.MONTHLY,
                                           name=dtyp.DATE))
