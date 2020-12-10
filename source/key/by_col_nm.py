# Copyright © 2020 API MixMaster LLC. All rights reserved.

import pandas as pd


def pk_by_col_nm(col_nm: str, df: pd.DataFrame):
    """
    Get and set
    """
    return df.set_index(col_nm)
