# Copyright © 2020 API MixMaster LLC. All rights reserved.

import pandas as pd
import numpy as np

from source.constants import TIME_SERIES
from source.data_set import DataSet, Col
from source.post_process import post_process
from source.spec import Spec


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

    spec = Spec(apis=dict(), target=dict(), col_renames=col_renames)
    ds = post_process(ds, spec)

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

    spec = Spec(apis=dict(), target=dict(), title=title)
    ds = post_process(ds, spec)

    assert ds.name == title


def test_remove_nan_rows():
    """
    Test that we remove the head and tail rows with NaN entries
    when post-processing.
    """
    index = pd.date_range(start='1/1/2020', periods=6, freq='1D')

    # make entries floats because pandas will convert the columns with NaNs
    # to floats anyway
    data = [[1., np.nan, 3.],
            [11., 22., np.nan],
            [111., 222., 333.],
            [1111., 2222., 3333.],
            [11111., np.nan, 33333.],
            [np.nan, 222222., 333333.]]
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

    # Spec doesn't ask for anything to be done.
    # We remove head and tail NaN rows by default.
    spec = Spec(apis=dict(), target=dict())
    ds = post_process(ds, spec)

    correct_df = df.copy()[2:-2]

    print(ds.data)
    print(correct_df)

    assert ds.data.equals(correct_df)


def test_col_formats():
    """
    Test that the AQL Spec can rename the joined DataSet's columns.
    """
    index = pd.date_range(start='1/1/2020', periods=3, freq='1D')
    data = [[.1, .2, .3],
            [.11, .22, .33],
            [.111, .222, .333]]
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

    col_formats = {'a': '.1%', 'b': '.1%', 'c': '.1%'}

    spec = Spec(apis=dict(), target=dict(), col_formats=col_formats)
    ds = post_process(ds, spec)

    correct_data = [
        ['10.0%', '20.0%', '30.0%'],
        ['11.0%', '22.0%', '33.0%'],
        ['11.1%', '22.2%', '33.3%']
    ]

    correct_df = pd.DataFrame(data=correct_data,
                              index=index,
                              columns=col_nms)

    assert ds.data.equals(correct_df)
