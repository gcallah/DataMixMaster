
import pandas as pd

ADD_COLS = 'label_col'


def add_cols(api: dict, df: pd.DataFrame):
    """
    Add user-specified columns to the DataFrame.
    """
    for col_nm, label in api.get(ADD_COLS, dict()).items():
        df[col_nm] = label

    return df
