
"""
Tests for our data_frame package.
"""

import pandas as pd

import datasource.data_source as dsrc
import datasource.data_frame as dfr


def test_add_cols():
    my_df = dfr.TEST_DF.copy()
    dfr.add_cols({'new_col': 'new_val'}, my_df)
    assert 'new_col' in my_df


def test_make_pk():
    """
    Make sure that after we make the primary key, we have a DatetimeIndex.
    """
    my_df = dfr.TEST_DF.copy()
    modified_df = dfr.make_pk(dsrc.GOOD_DSRC_JSON, my_df)
    assert isinstance(modified_df.index, pd.DatetimeIndex)
