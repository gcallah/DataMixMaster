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
    resample, select_col, type_ds, format_ds, rename_col, post_filter
)


def test_rename_col():
    """
    Test that we can rename a DataSet's columns.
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

    rename_col(ds, 'a', 'z')

    correct_col_nms = ['z', 'b', 'c']
    correct_df = pd.DataFrame(data=data,
                              index=index,
                              columns=correct_col_nms)

    correct_cols = [Col(name=col_nm) for col_nm in correct_col_nms]

    correct_ds = DataSet(
        name="test ds",
        descr="test ds",
        dtype=TIME_SERIES,
        stype="1M",
        cols=correct_cols,
        df=correct_df
    )

    assert ds == correct_ds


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


def test_downsample():
    """
    Test that we can downsample a DataSet.
    """
    index = pd.date_range(start='1/1/2020', periods=4, freq='1D')
    data = [[1, 1], [2, 2], [3, 3], [4, 4]]
    col_nms = ['val', 'val2']

    cols = [
        Col(name='val'),
        Col(name='val2')
    ]

    df = pd.DataFrame(data=data,
                      index=index,
                      columns=col_nms)

    ds = DataSet(name='test',
                 descr='test transform from monthly to yearly',
                 dtype=TIME_SERIES,
                 stype='1D',
                 cols=cols,
                 df=df)

    ds = resample(ds, '2D', 'mean')

    correct_index = pd.date_range(start='1/1/2020', periods=2, freq='2D')
    correct_data = [[1.5, 1.5], [3.5, 3.5]]
    correct_col_nms = ['val', 'val2']

    correct_df = pd.DataFrame(data=correct_data,
                              index=correct_index,
                              columns=correct_col_nms)

    correct_ds = DataSet(name='test',
                         descr='test transform from yearly to monthly',
                         dtype=TIME_SERIES,
                         stype='2D',
                         cols=[Col(name='val'), Col('val2')],
                         df=correct_df
                         )

    assert ds == correct_ds


def test_downsample_days_to_months():
    """
    Test that we can downsample a daily dataset to a monthly dataset. Ensure
    that the resulting index uses the first of the month for every month.
    """
    # Make dates cover Jan, Feb, and first day of march.
    periods = 60
    index = pd.date_range(
        start='1/1/2021', periods=periods, freq='1D'
    )
    data = [1] * periods
    col_nms = ['val']

    cols = [
        Col(name='val')
    ]

    df = pd.DataFrame(data=data,
                      index=index,
                      columns=col_nms)

    ds = DataSet(name='test',
                 descr='test transform from daily to monthly',
                 dtype=TIME_SERIES,
                 stype=f'1{DAY}',
                 cols=cols,
                 df=df)

    ds = resample(ds, '1M', 'sum')

    correct_index = pd.date_range(
        start='1/1/2021', periods=3, freq='1MS'
    )
    correct_data = [31, 28, 1]
    correct_col_nms = ['val']

    correct_df = pd.DataFrame(data=correct_data,
                              index=correct_index,
                              columns=correct_col_nms)

    correct_ds = DataSet(name='test',
                         descr='test transform from daily to monthly',
                         dtype=TIME_SERIES,
                         stype=f'1{END_MONTH}',
                         cols=[Col(name='val')],
                         df=correct_df
                         )

    assert ds == correct_ds


def test_downsample_months_to_years():
    """
    Test that we can downsample a monthly dataset to a yearly dataset. Ensure
    that the resulting index uses the first of the date for every year.
    """
    # Make months cover 2021, 2022, and half of 2023
    periods = 30
    index = pd.date_range(
        start='1/1/2021', periods=periods, freq='1M'
    )
    data = [1] * periods
    col_nms = ['val']

    cols = [
        Col(name='val')
    ]

    df = pd.DataFrame(data=data,
                      index=index,
                      columns=col_nms)

    ds = DataSet(name='test',
                 descr='test transform from daily to monthly',
                 dtype=TIME_SERIES,
                 stype='1M',
                 cols=cols,
                 df=df)

    ds = resample(ds, f'1{END_YEAR}', 'sum')

    correct_index = pd.date_range(
        start='1/1/2021', periods=3, freq='1YS'
    )
    correct_data = [12, 12, 6]
    correct_col_nms = ['val']

    correct_df = pd.DataFrame(data=correct_data,
                              index=correct_index,
                              columns=correct_col_nms)

    correct_ds = DataSet(name='test',
                         descr='test transform from daily to monthly',
                         dtype=TIME_SERIES,
                         stype=f'1{END_YEAR}',
                         cols=[Col(name='val')],
                         df=correct_df
                         )

    assert ds == correct_ds


def test_downsample_days_to_weeks():
    """
    Test that we can downsample a daily to a weekly dataset (in Pandas,
    the 1W freq defaults to occur on Sundays).
    """
    periods = 26
    index = pd.date_range(
        start='1/1/2021', periods=periods, freq=f'1{DAY}'
    )
    data = [1] * periods
    col_nms = ['val']

    cols = [
        Col(name='val')
    ]

    df = pd.DataFrame(data=data,
                      index=index,
                      columns=col_nms)

    ds = DataSet(name='test',
                 descr='test transform from daily to monthly',
                 dtype=TIME_SERIES,
                 stype=f'1{DAY}',
                 cols=cols,
                 df=df)

    ds = resample(ds, f'1{WEEK}', 'sum')

    correct_index = pd.date_range(
        start='2021-01-03', end='2021-01-31', freq=f'1{WEEK}'
    )
    correct_data = [3, 7, 7, 7, 2]
    correct_col_nms = ['val']

    correct_df = pd.DataFrame(data=correct_data,
                              index=correct_index,
                              columns=correct_col_nms)

    correct_ds = DataSet(name='test',
                         descr='test transform from daily to monthly',
                         dtype=TIME_SERIES,
                         stype=f'1{WEEK}',
                         cols=[Col(name='val')],
                         df=correct_df
                         )

    assert ds == correct_ds


def test_downsample_months_to_quarters():
    """
    Test that we can downsample a monthly to a quarterly dataset.
    """
    # Make dates cover Jan, Feb, and first day of march.
    periods = 24
    index = pd.date_range(
        start='1/1/2021', periods=periods, freq='1M'
    )
    data = [1] * periods
    col_nms = ['val']

    cols = [
        Col(name='val')
    ]

    df = pd.DataFrame(data=data,
                      index=index,
                      columns=col_nms)

    ds = DataSet(name='test',
                 descr='test transform from daily to monthly',
                 dtype=TIME_SERIES,
                 stype='1D',
                 cols=cols,
                 df=df)

    ds = resample(ds, '1Q', 'sum')

    correct_num_quarters = int(periods/3)
    correct_index = pd.date_range(
        start='1/1/2021', periods=correct_num_quarters, freq='1Q'
    )
    correct_data = [3] * correct_num_quarters
    correct_col_nms = ['val']

    correct_df = pd.DataFrame(data=correct_data,
                              index=correct_index,
                              columns=correct_col_nms)

    correct_ds = DataSet(name='test',
                         descr='test transform from daily to monthly',
                         dtype=TIME_SERIES,
                         stype=f'1{QUARTER}',
                         cols=[Col(name='val')],
                         df=correct_df
                         )

    assert ds == correct_ds


def test_upsample():
    """
    Test that we can upsample a dataset.
    """

    index = pd.date_range(
        start='1/1/2020', periods=2, freq='1Y'
    )
    data = [1, 2]
    col_nms = ['val']

    cols = [
        Col(name='val')
    ]

    df = pd.DataFrame(data=data,
                      index=index,
                      columns=col_nms)

    ds = DataSet(name='test',
                 descr='test transform from yearly to monthly',
                 dtype=TIME_SERIES,
                 stype='1Y',
                 cols=cols,
                 df=df)

    ds = resample(ds, '1M', 'ffill')

    correct_index = pd.date_range(
        start='1/1/2020', periods=24, freq='1MS'
    )

    correct_data = [1, 1, 1, 1, 1, 1,
                    1, 1, 1, 1, 1, 1,
                    2, 2, 2, 2, 2, 2,
                    2, 2, 2, 2, 2, 2]
    correct_col_nms = ['val']

    correct_df = pd.DataFrame(data=correct_data,
                              index=correct_index,
                              columns=correct_col_nms,
                              dtype='int64')

    correct_ds = DataSet(name='test',
                         descr='test transform from yearly to monthly',
                         dtype=TIME_SERIES,
                         stype='1M',
                         cols=[Col(name='val')],
                         df=correct_df
                         )

    assert ds == correct_ds


def test_select_col():
    """
    Test that we can select one column from a DataSet.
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
    df = pd.DataFrame(data=['3', '33', '333'],
                      index=correct_index,
                      columns=['c'])

    correct_ds = DataSet(
        name='test',
        descr='some descr',
        dtype=TIME_SERIES,
        stype='1D',
        cols=[Col(name='c')],
        df=df
    )

    select_col(ds, 'c')

    assert ds == correct_ds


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


def test_unknown_filter_kind():
    """
    Tests that we raise exception when we try to filter a DataSet using an
    unknown filter kind.
    """
    ds = DataSet(name='test', descr='test descr')
    with pytest.raises(UnknownPostFilterKind):
        post_filter(ds, 'unknown filter kind')
