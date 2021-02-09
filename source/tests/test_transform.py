# Copyright © 2020 API MixMaster LLC. All rights reserved.
from unittest.mock import Mock

import pandas as pd
import pytest

from exceptions.exceptions import UnknownPostFilterKind
from source.constants import TIME_SERIES
from source.data_set import DataSet, Col
from aql.spec import ColSpec, RowSpec, Target, assemble_spec
from source.transform import (
    transform, resample, select_col,
    type_ds, format_ds, rename_col, post_filter
)


def test_transform_from_monthly_to_yearly():
    """
    Test transforming a monthly dataset that spans two years into
    a yearly dataset. Since we have to choose a downsampling method,
    we group the values per year by taking the mean.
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

    api_spec = Mock(api_id=987654321,
                    col_specs=[ColSpec(col_nms=['val'],
                                       func='mean',
                                       type_='float64'),
                               ColSpec(col_nms=['val2'],
                                       func='min',
                                       type_='float64')],
                    row_specs=[],
                    index=None)

    target = Target(freq='2D')

    ds = transform(ds, api_spec, target)

    correct_index = pd.date_range(start='1/1/2020', periods=2, freq='2D')
    correct_data = [[1.5, 1.0], [3.5, 3.0]]
    correct_col_nms = ['val', 'val2']

    correct_df = pd.DataFrame(data=correct_data,
                              index=correct_index,
                              columns=correct_col_nms)

    assert ds.data.equals(correct_df)


@pytest.mark.skip("Expected behavior for the AQL query needs definition.")
def test_transform_from_yearly_to_monthly():
    """
    Test transforming a yearly dataset that spans two years into
    a monthly dataset. Since we have to choose a upsampling method,
    we extrapolate the values to months by forward filling.
    """

    index = pd.date_range(
        start='1/1/2020', periods=2, freq='1YS'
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
                 stype='1YS',
                 cols=cols,
                 df=df)

    api_spec = Mock(api_id=987654321,
                    col_specs=[ColSpec(col_nms=col_nms,
                                       func='ffill',
                                       type_='float64')],
                    row_specs=[],
                    index=None)

    target = Target(freq='1MS')

    ds = transform(ds, api_spec, target)

    correct_index = pd.date_range(
        start='1/1/2020', periods=24, freq='1MS'
    )
    correct_data = [1.0, 1.0, 1.0, 1.0, 1.0, 1.0,
                    1.0, 1.0, 1.0, 1.0, 1.0, 1.0,
                    2.0, 2.0, 2.0, 2.0, 2.0, 2.0,
                    2.0, 2.0, 2.0, 2.0, 2.0, 2.0]
    correct_col_nms = ['val']

    correct_df = pd.DataFrame(data=correct_data,
                              index=correct_index,
                              columns=correct_col_nms,
                              dtype='float64')

    assert ds.data.equals(correct_df)


def test_downsample_origin():
    """
    Test adjusting the origin when downsampling.
    """
    index = pd.date_range(start='2020-01-01', periods=24, freq='1D')
    data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12,
            13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24]
    col_nms = ['val']

    df = pd.DataFrame(data=data,
                      index=index,
                      columns=col_nms)

    cols = [
        Col(name='val')
    ]

    ds = DataSet(name='test',
                 descr='test transform from monthly to yearly',
                 dtype=TIME_SERIES,
                 stype='1D',
                 cols=cols,
                 df=df)

    api_spec = Mock(api_id=987654321,
                    col_specs=[ColSpec(col_nms=col_nms,
                                       func='mean',
                                       type_='float64')],
                    row_specs=[],
                    index=None)

    target = Target(freq='7D', origin='2020-01-02')
    ds = transform(ds, api_spec, target)

    correct_index = pd.to_datetime(['2019-12-26', target.origin, '2020-01-09',
                                    '2020-01-16', '2020-01-23'])
    correct_data = [1.0, 5.0, 12.0, 19.0, 23.5]
    correct_col_nms = ['val']

    correct_df = pd.DataFrame(data=correct_data,
                              index=correct_index,
                              columns=correct_col_nms)

    assert ds.data.equals(correct_df)


def test_filter_by_start_date():
    """
    Test that we can filter out rows earlier than the given start date.
    """
    index = pd.date_range(start='2020-01-01', periods=24, freq='1D')
    data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12,
            13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24]
    col_nms = ['val']

    df = pd.DataFrame(data=data,
                      index=index,
                      columns=col_nms)

    cols = [
        Col(name='val')
    ]

    ds = DataSet(name='test',
                 descr='test transform from monthly to yearly',
                 dtype=TIME_SERIES,
                 stype='1D',
                 cols=cols,
                 df=df)

    api_spec = Mock(api_id=987654321,
                    col_specs=[],
                    row_specs=[],
                    index=None)

    target = Target(start='2020-01-12')
    ds = transform(ds, api_spec, target)

    correct_index = pd.date_range(start=target.start, periods=13, freq='1D')
    correct_data = [12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24]
    correct_col_nms = ['val']

    correct_df = pd.DataFrame(data=correct_data,
                              index=correct_index,
                              columns=correct_col_nms)

    assert ds.data.equals(correct_df)


def test_select_columns():
    """
    Test that the Spec can select columns to keep in the DataSet and exclude
    the others.
    """

    index = pd.date_range(start='1/1/2020', periods=3, freq='1D')
    data = [[1, 2, 3],
            [11, 22, 33],
            [111, 222, 333]]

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

    api_spec = Mock(api_id=987654321,
                    col_specs=[ColSpec(col_nms=['a', 'c'],
                                       func=None,
                                       type_=None)],
                    row_specs=[],
                    index=None)

    target = Target()

    ds = transform(ds, api_spec, target)

    correct_index = pd.date_range(start='1/1/2020', periods=3, freq='1D')
    correct_data = [[1, 3],
                    [11, 33],
                    [111, 333]]
    correct_col_nms = ['a', 'c']

    correct_df = pd.DataFrame(data=correct_data,
                              index=correct_index,
                              columns=correct_col_nms)

    assert ds.data.equals(correct_df)


def test_rows_with_uncastible_data():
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

    api_spec = Mock(api_id=987654321,
                    col_specs=[ColSpec(col_nms=['a'],
                                       func=None,
                                       type_='float64'),
                               ColSpec(col_nms=['b'],
                                       func=None,
                                       type_='int64')],
                    row_specs=[],
                    index=None)

    target = Target()

    ds = transform(ds, api_spec, target)

    correct_index = pd.DatetimeIndex(['1/1/2020', '1/3/2020'])
    correct_data = [[1.0, 2],
                    [111.0, 222]]
    correct_col_nms = ['a', 'b']

    correct_df = pd.DataFrame(data=correct_data,
                              index=correct_index,
                              columns=correct_col_nms)

    assert ds.data.equals(correct_df)


def test_row_filter():
    """
    Test that we can filter rows for the condition where the column equals
    a specified value.
    """
    index = pd.date_range(start='1/1/2020', periods=3, freq='1D')
    data = [['1', '2', '3'],
            ['11', '22', '33'],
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

    api_spec = Mock(api_id=987654321,
                    row_specs=[RowSpec(cond="b == '22'")],
                    col_specs=[],
                    index=None)

    target = Target()

    ds = transform(ds, api_spec, target)

    correct_index = pd.DatetimeIndex(['1/2/2020'])
    correct_data = [['11', '22', '33']]
    correct_col_nms = ['a', 'b', 'c']

    correct_df = pd.DataFrame(data=correct_data,
                              index=correct_index,
                              columns=correct_col_nms)

    assert ds.data.equals(correct_df)


def test_index_shift():
    """
    Test adjusting the index by a timedelta.
    """
    index = pd.date_range(start='1/1/2020', periods=3, freq='1D')
    data = [['1', '2', '3'],
            ['11', '22', '33'],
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

    api_spec = Mock(api_id=987654321,
                    row_specs=[],
                    col_specs=[],
                    index=Mock(shift='1D'))

    target = Target()

    ds = transform(ds, api_spec, target)

    correct_index = pd.date_range(start='1/2/2020', periods=3, freq='1D')
    correct_data = [['1', '2', '3'],
                    ['11', '22', '33'],
                    ['111', '222', '333']]

    correct_col_nms = ['a', 'b', 'c']

    correct_df = pd.DataFrame(data=correct_data,
                              index=correct_index,
                              columns=correct_col_nms)

    assert ds.data.equals(correct_df)


def test_diff():
    """
    Test adjusting the index by a timedelta.
    """
    index = pd.date_range(start='1/1/2020', periods=3, freq='1D')
    data = [[1, 2, 3],
            [11, 22, 33],
            [111, 222, 333]]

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

    api_spec = Mock(api_id=987654321,
                    row_specs=[],
                    col_specs=[ColSpec(
                        col_nms=['a', 'b', 'c'],
                        func='diff',
                        type_='Int64'
                    )],
                    index=None)

    target = Target()

    ds = transform(ds, api_spec, target)

    correct_index = pd.date_range(start='1/1/2020', periods=3, freq='1D')
    correct_data = [[pd.NA, pd.NA, pd.NA],
                    [10, 20, 30],
                    [100, 200, 300]]

    correct_col_nms = ['a', 'b', 'c']

    correct_df = pd.DataFrame(data=correct_data,
                              index=correct_index,
                              columns=correct_col_nms).astype('Int64')

    assert ds.data.equals(correct_df)


def test_downsample_closure():
    """
    Test that we can adjust which end interval will be closed as we downsample.
    """
    index = pd.date_range(start='1/1/2020', periods=15, freq='1D')
    data = [1, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 3]

    df = pd.DataFrame(index=index,
                      data=data,
                      columns=['a'])

    cols = [
        Col(name='a')
    ]

    ds = DataSet(name='test',
                 descr='test transform from monthly to yearly',
                 dtype=TIME_SERIES,
                 stype='1D',
                 cols=cols,
                 df=df)

    api_spec = Mock(api_id=987654321,
                    row_specs=[],
                    col_specs=[ColSpec(
                        col_nms=['a'],
                        func='sum',
                        type_='Int64',
                        closed='right'
                    )],
                    index=None)

    target = Target(freq='7D')

    ds = transform(ds, api_spec, target)

    index = pd.date_range(start='12/25/2019', periods=3, freq='7D')
    data = [1, 2, 3]
    correct_df = pd.DataFrame(index=index,
                              data=data,
                              columns=['a'],
                              dtype='Int64')

    assert ds.data.equals(correct_df)


def test_downsample_label():
    """
    Test that we can adjust which end of the interval will be serve to label
    the index.
    """
    index = pd.date_range(start='1/1/2020', periods=15, freq='1D')
    data = [1, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 3]

    df = pd.DataFrame(index=index,
                      data=data,
                      columns=['a'])

    cols = [
        Col(name='a')
    ]

    ds = DataSet(name='test',
                 descr='test transform from monthly to yearly',
                 dtype=TIME_SERIES,
                 stype='1D',
                 cols=cols,
                 df=df)

    api_spec = Mock(api_id=987654321,
                    row_specs=[],
                    col_specs=[ColSpec(
                        col_nms=['a'],
                        func='sum',
                        type_='Int64',
                        closed='right',
                        label='right'
                    )],
                    index=None)

    target = Target(freq='7D')

    ds = transform(ds, api_spec, target)

    index = pd.date_range(start='01/01/2020', periods=3, freq='7D')
    data = [1, 2, 3]
    correct_df = pd.DataFrame(index=index,
                              data=data,
                              columns=['a'],
                              dtype='Int64')

    assert ds.data.equals(correct_df)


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

    col_renames = {'a': 'Z', 'b': 'Y', 'c': 'X'}

    spec = assemble_spec(spec_str="""
    APIs:
      "0":
        cols:
          - names: [a, b, c]
            rename:
              a: Z
              b: Y
              c: X
    """)
    ds = transform(ds, spec.api_specs[0], spec.target)

    actual_col_nms = [col.name for col in ds.cols]
    expected_cols = list(col_renames.values())
    assert actual_col_nms == expected_cols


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

    spec = assemble_spec(spec_str="""
    APIs:
      "0":
        cols:
          - names: [a, b, c]
            format:
              a: ".1%"
              b: ".1%"
              c: ".1%"
    """)

    ds = transform(ds, spec.api_specs[0], spec.target)

    correct_data = [
        ['10.0%', '20.0%', '30.0%'],
        ['11.0%', '22.0%', '33.0%'],
        ['11.1%', '22.2%', '33.3%']
    ]

    correct_df = pd.DataFrame(data=correct_data,
                              index=index,
                              columns=col_nms)

    assert ds.data.equals(correct_df)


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


@pytest.mark.skip("Expected behavior for the AQL query needs definition.")
def test_upsample():
    """
    Test that we can upsample a dataset.
    """

    index = pd.date_range(
        start='1/1/2020', periods=2, freq='1YS'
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
                 stype='1YS',
                 cols=cols,
                 df=df)

    ds = resample(ds, '1MS', 'ffill')

    print(f'{ds=}')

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
                              dtype='float64')

    correct_ds = DataSet(name='test',
                         descr='test transform from yearly to monthly',
                         dtype=TIME_SERIES,
                         stype='1YS',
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
