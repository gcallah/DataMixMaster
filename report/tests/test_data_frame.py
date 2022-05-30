
"""
Tests for our data_frame package.
"""

import report.data_frame as dfr


def test_add_cols():
    my_df = dfr.TEST_DF.copy()
    dfr.add_cols({'new_col': 'new_val'}, my_df)
    assert 'new_col' in my_df
