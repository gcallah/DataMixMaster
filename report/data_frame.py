
"""
Starting to encapsulate Pandas DataFrames in this module.
"""

import pandas as pd

import datasource.stype as styp
import datasource.dtype as dtyp


def add_cols(cols_to_add: dict, df: pd.DataFrame):
    """
    Add user-specified columns to the DataFrame.
    `label` is a string that will be the col value throughout.
    """
    for col_nm, label in cols_to_add.items():
        df[col_nm] = label
    return df


TEST_COL_NM = 'a'

TEST_DF = pd.DataFrame(columns=[TEST_COL_NM],
                       data=[1, 2],
                       index=pd.date_range('2020-01-01',
                                           periods=2, freq=styp.MONTHLY,
                                           name=dtyp.DATE))
