# Copyright © 2020 API MixMaster LLC. All rights reserved.

import pandas as pd
import numpy as np

from source.common import TIME_SERIES
from source.data_set import DataSet, Col
from source.post_process import post_process


def test_rename_columns():
    """
    Test that the AQL Spec can rename the joined DataSet's columns.
    """
    index = pd.date_range(start='1/1/2020', periods=3, freq='1D')
    data = [[1, 2, 3],
            [11, 22, 33],
            [111, 222, 333]]
    col_nms = ['a', 'b', 'c']

    df = pd.DataFrame(data=data,
                      index=index,
                      columns=col_nms)

    cols = [Col(name=col_nm) for col_nm in col_nms]

    ds = DataSet(
        name="test ds",
        descr="test ds",
        dtype=TIME_SERIES,
        stype="1M",
        cols=cols,
        df=df
    )

    col_renames = {'a': 'Z', 'b': 'X', 'c': 'Y'}

    ds = post_process(ds, col_renames)

    actual_col_nms = [col.name for col in ds.cols]
    expected_cols = list(col_renames.values())
    assert actual_col_nms == expected_cols


def test_rename_dataset():
    """
    Test that the AQL Spec can rename the joined DataSet's name.
    """
    index = pd.date_range(start='1/1/2020', periods=3, freq='1D')
    data = [[1, 2, 3],
            [11, 22, 33],
            [111, 222, 333]]
    col_nms = ['a', 'b', 'c']

    df = pd.DataFrame(data=data,
                      index=index,
                      columns=col_nms)

    ds = DataSet(
        name="my name shouldn't end up being this",
        descr="test ds",
        dtype=TIME_SERIES,
        stype="1M",
        df=df
    )

    title = 'I expect that you call me this.'

    ds = post_process(ds, title=title)

    assert ds.name == title


def test_remove_nan_rows():
    """
    Test that we remove rows with NaN entries when post-processing.
    """
    index = pd.date_range(start='1/1/2020', periods=3, freq='1D')

    # make entries floats because pandas will convert the columns with NaNs
    # to floats anyway
    data = [[1., 2., 3.],
            [11., 22., np.nan],
            [np.nan, 222., 333.]]
    col_nms = ['a', 'b', 'c']

    df = pd.DataFrame(data=data,
                      index=index,
                      columns=col_nms)

    ds = DataSet(
        name="test ds",
        descr="test ds",
        dtype=TIME_SERIES,
        stype="1M",
        df=df
    )

    ds = post_process(ds)

    index = pd.date_range(start='1/1/2020', periods=1, freq='1D')
    data = [[1., 2., 3.]]
    col_nms = ['a', 'b', 'c']

    correct_df = pd.DataFrame(data=data,
                              index=index,
                              columns=col_nms)

    print(f'dat {ds.data}')
    print(f'cor {correct_df}')

    assert ds.data.equals(correct_df)
