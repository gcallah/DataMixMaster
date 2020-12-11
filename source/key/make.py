# Copyright © 2020 API MixMaster LLC. All rights reserved.
"""
This class supports various methods of determining a DataSet's primary key
after an API call.
"""

import pandas as pd

from source.common import DTYPE, STYPE
from source.key.discover import PKDiscover
from source.key.by_col_nm import pk_by_col_nm
from source.key.multi_col_date import multi_col_date

KEY_TYPE = 'key_type'
DEF_KEY_TYPE = 1


def make_pk(api: dict, df: pd.DataFrame) -> pd.DataFrame:
    """
    Finds and creates a DataFrame's index from a DataFrame's columns.
    """
    key_type = api.get(KEY_TYPE, DEF_KEY_TYPE)
    method = _KEY_TYPE_METHOD[key_type]
    return method(api, df)


def _discover(api: dict, df: pd.DataFrame) -> pd.DataFrame:
    """
    Attempts to find and create a DataFrame's index using heuristics for the
    DataSet's dtype and stype.
    """
    return PKDiscover(
        api.get(DTYPE),
        api.get(STYPE)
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


_KEY_TYPE_METHOD = {
    1: _discover,
    2: _by_column_name,
    3: _multi_col_datetime
}
