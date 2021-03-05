# Copyright © 2020-2021 API MixMaster LLC. All rights reserved.

import pandas as pd

ADD_COLS = 'add_cols'


def add_cols(api: dict, df: pd.DataFrame):
    """
    Add user-specified columns to the DataFrame.
    """
    for col_nm, label in api.get(ADD_COLS, dict()).items():
        df[col_nm] = label
    return df
