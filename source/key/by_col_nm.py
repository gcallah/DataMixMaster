# Copyright © 2020 API MixMaster LLC. All rights reserved.
"""
This file is for setting the primary key where we're given the name of column
that will serve as the primary key.
"""

import pandas as pd


def pk_by_col_nm(col_nm: str, df: pd.DataFrame):
    """
    Set col with col_nm as the DataFrame's index.
    """
    return df.set_index(col_nm)
