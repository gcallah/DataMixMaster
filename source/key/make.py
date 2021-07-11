# Copyright © 2020 API MixMaster LLC. All rights reserved.
"""
This class supports various methods of determining a DataSet's primary key
after an API call.
"""

import pandas as pd

import common.time_fmts as tfmt
import source.data_set as ds

from source.constants import TIME_SERIES
from source.key.discover import PKDiscover
from source.key.by_col_nm import pk_by_col_nm
from source.key.multi_col_date import multi_col_date
from source.key.name import get_common_pk_nm

KEY_TYPE = 'key_type'
DISCOVER = 1
BY_COL_NM = 2
MULTI_COL_DATETIME = 3
NO_OP = 4
DEF_KEY_TYPE = DISCOVER


def make_pk(api: dict, df: pd.DataFrame) -> pd.DataFrame:
    """
    Finds and creates a DataFrame's index from a DataFrame's columns.
    """
    key_type = api.get(KEY_TYPE, DEF_KEY_TYPE)
    ms = _KEY_TYPE_METHODS[key_type]
    for m in ms:
        df = m(api, df)
    return df


def _discover(api: dict, df: pd.DataFrame) -> pd.DataFrame:
    """
    Attempts to find and create a DataFrame's index using heuristics for the
    DataSet's dtype and stype.
    """
    return PKDiscover(
        api.get(ds.DTYPE),
        api.get(ds.STYPE)
    ).set_pk(df)


def _by_column_name(api: dict, df: pd.DataFrame) -> pd.DataFrame:
    return pk_by_col_nm(
        col_nm=api.get('pk_nm'),
        df=df
    )


def _multi_col_datetime(api: dict, df: pd.DataFrame) -> pd.DataFrame:
    return multi_col_date(
        api=api,
        df=df
    )


def _format(api: dict, df: pd.DataFrame) -> pd.DataFrame:
    """
    We rename the primary key to a common name to easily
    merge DataFrames later on.
    """
    common_pk_nm = get_common_pk_nm(api.get(ds.DTYPE),
                                    api.get(ds.STYPE))

    df.index = df.index.rename(common_pk_nm)

    _type_index(api.get(ds.DTYPE), api.get(ds.STYPE), df)

    return df


def _type_index(dtype, stype, df):
    """
    Type-casts DataFrame index.
    """
    if dtype == TIME_SERIES:
        df.index = pd.to_datetime(df.index)
        fmt = tfmt.get_date_fmt(stype)
        df.index = df.index.strftime(fmt)
        df.index = pd.to_datetime(df.index)
    return df


def _sort(_: dict, df: pd.DataFrame):
    """
    Sorts DataFrame index.
    """
    return df.sort_index()


_KEY_TYPE_METHODS = {
    DISCOVER: [_discover, _format, _sort],
    BY_COL_NM: [_by_column_name, _format, _sort],
    MULTI_COL_DATETIME: [_multi_col_datetime, _format, _sort],
    NO_OP: []
}
