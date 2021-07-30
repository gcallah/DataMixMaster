# Copyright © 2020 API MixMaster LLC. All rights reserved.
import pandas as pd
import pytest

from exceptions.exceptions import UnknownPostFilterKind
from source.constants import (
    TIME_SERIES, QUARTER, WEEK, DAY, END_MONTH,
    END_YEAR
)
from source.data_set import DataSet, Col
from source.transform import (
    type_ds, format_ds
)


def test_format():
    """
    Test format_ds.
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

    format_ds(ds, ".1%")

    correct_data = [
        ['10.0%', '20.0%', '30.0%'],
        ['11.0%', '22.0%', '33.0%'],
        ['11.1%', '22.2%', '33.3%']
    ]

    correct_df = pd.DataFrame(data=correct_data,
                              index=index,
                              columns=col_nms)

    assert ds.data.equals(correct_df)


def test_type_col():
    """
    Test that we can type all the columns of a DataSet to one type.
    """
    index = pd.date_range(start='1/1/2020', periods=3, freq='1D')
    data = [['1', '2', '3'],
            ['11', '22', '33'],
            ['111', '222', '333']]

    col_nms = ['a', 'b', 'c']

    df = pd.DataFrame(data=data,
                      index=index,
                      columns=col_nms)

    ds = DataSet(
        name='test',
        descr='some descr',
        dtype=TIME_SERIES,
        stype='1D',
        cols=[
            Col(name='a'),
            Col(name='b'),
            Col(name='c')],
        df=df
    )

    correct_index = pd.date_range(start='1/1/2020', periods=3, freq='1D')
    correct_data = [
        [1, 2, 3],
        [11, 22, 33],
        [111, 222, 333]
    ]

    df = pd.DataFrame(data=correct_data,
                      index=correct_index,
                      columns=col_nms)

    correct_ds = DataSet(
        name='test',
        descr='some descr',
        dtype=TIME_SERIES,
        stype='1D',
        cols=[
            Col(name='a', type_='int64'),
            Col(name='b', type_='int64'),
            Col(name='c', type_='int64')],
        df=df
    )

    type_ds(ds, 'int64')

    assert ds == correct_ds


def test_type_col_some_non_int_data():
    """
    Test that rows with data that can't be cast to the requested type are
    removed from the result DataSet.
    """
    index = pd.date_range(start='1/1/2020', periods=3, freq='1D')
    data = [['1', '2', '3'],
            ['11', '.', '33'],
            ['111', '222', '333']]

    col_nms = ['a', 'b', 'c']

    df = pd.DataFrame(data=data,
                      index=index,
                      columns=col_nms)

    cols = [
        Col(name='a'),
        Col(name='b'),
        Col(name='c')
    ]

    ds = DataSet(name='test',
                 descr='test transform from monthly to yearly',
                 dtype=TIME_SERIES,
                 stype='1D',
                 cols=cols,
                 df=df)

    ds = type_ds(ds, 'int64')

    correct_index = pd.DatetimeIndex(['1/1/2020', '1/3/2020'])
    correct_data = [[1, 2, 3],
                    [111, 222, 333]]
    correct_col_nms = ['a', 'b', 'c']

    correct_df = pd.DataFrame(data=correct_data,
                              index=correct_index,
                              columns=correct_col_nms)

    assert ds.data.equals(correct_df)
