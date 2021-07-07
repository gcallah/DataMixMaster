# Copyright © 2021 API MixMaster LLC. All rights reserved.

import os
import traceback
import warnings
from pathlib import Path
from unittest.mock import patch

import numpy as np
import pandas as pd
import pytest

from aql.obj import AQLSourceID
from aql.parse import parse_aql, ID
from source.constants import TIME_SERIES
from source.data_set import DataSet, Col, DESC
from source.key.name import get_common_pk_nm
from source.response_parser import HORIZONTAL, VERTICAL
from source.tests.decorators import force_external_calls

AQL_DIR = os.getenv("AQL_DIR", default="aql")
SAMPLES_DIR = "yaml_samples"


@patch.object(DataSet, 'from_api_call')
def test_default_column_specs_downsample(from_api_call):
    """
    Test that if the DataSet's frequency does not match the target frequency
    and if the aql does not provide a downsampling function, that we use our
    own downsampling function.
    """
    index = pd.date_range(start='2020-01-01', periods=24, freq='1D')
    index.name = get_common_pk_nm(TIME_SERIES, '1D')
    data = {'val': ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11',
                    '12', '13', '14', '15', '16', '17', '18', '19', '20', '21',
                    '22', '23', '24'],
            'fetch_date': '2021-01-01'}
    df = pd.DataFrame(data,
                      index=index)
    ds = DataSet(name='test',
                 descr='test transform from monthly to yearly',
                 dtype=TIME_SERIES,
                 stype='1D',
                 cols=[Col(col_nm) for col_nm in data],
                 df=df)
    from_api_call.return_value = ds
    yaml_text = f"""
     before-queries:
       freq: 7D

     queries:
       - id: 987654321
    """
    ds = parse_aql(yaml_text).exec()
    correct_index = pd.to_datetime(['2020-01-01', '2020-01-08', '2020-01-15',
                                    '2020-01-22'])
    correct_data = {'val': [4.0, 11.0, 18.0, 23.0],
                    'fetch_date': '2021-01-01'}
    correct_df = pd.DataFrame(data=correct_data,
                              index=correct_index)
    assert ds.data.equals(correct_df)


@patch.object(DataSet, 'from_api_call')
def test_default_column_specs_upsample(from_api_call):
    """
    Test that if the DataSet's frequency does not match the target frequency
    and if the aql does not provide a upsampling function, that we use our
    own upsampling function.
    """
    index = pd.date_range(
        start='1/1/2020', periods=2, freq='1Y'
    )
    data = ['1', '2']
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
    from_api_call.return_value = ds
    yaml_text = """
    before-queries:
      freq: 1M
    queries:
      - id: 987654321
    """
    ds = parse_aql(yaml_text).exec()
    correct_index = pd.date_range(
        start='1/1/2020', periods=24, freq='1MS'
    )
    correct_data = ['1', '1', '1', '1', '1', '1',
                    '1', '1', '1', '1', '1', '1',
                    '2', '2', '2', '2', '2', '2',
                    '2', '2', '2', '2', '2', '2',]
    correct_col_nms = ['val']
    correct_df = pd.DataFrame(data=correct_data,
                              index=correct_index,
                              columns=correct_col_nms)
    assert ds.data.equals(correct_df)


@patch.object(DataSet, 'from_api_call')
def test_reduce(from_api_call):
    index = pd.date_range(start='1/1/2020', periods=3, freq='1M')
    index.name = get_common_pk_nm(TIME_SERIES, '1M')
    data = [[1, 2, 3],
            [11, 22, 33],
            [111, 222, 333]]
    col_nms = ['a', 'b', 'c']
    df = pd.DataFrame(data=data,
                      index=index,
                      columns=col_nms)
    ds1 = DataSet(
        name="test ds",
        descr="test ds",
        tag="987654321",
        dtype=TIME_SERIES,
        stype="1M",
        cols=[Col(name='a'), Col(name='b'), Col(name='c')],
        df=df
    )
    index2 = pd.date_range(start='1/1/2020', periods=3, freq='1M')
    index2.name = get_common_pk_nm(TIME_SERIES, '1M')
    data2 = [[1, 2, 3],
             [11, 22, 33],
             [111, 222, 333]]
    col_nms2 = ['a', 'b', 'c']
    df2 = pd.DataFrame(data=data2,
                       index=index2,
                       columns=col_nms2)
    ds2 = DataSet(
        name="test ds",
        descr="test ds",
        tag="123456789",
        dtype=TIME_SERIES,
        stype="1M",
        cols=[Col(name='a'), Col(name='b'), Col(name='c')],
        df=df2
    )
    from_api_call.side_effect = [
        ds1,
        ds2
    ]
    yaml_text = """
    queries:
      - id: 987654321
      - id: 123456789

    reduce:
      ids: [987654321, 123456789]
      func: add
    """
    res_ds = parse_aql(yaml_text).exec()
    crt_index = pd.date_range(start='1/1/2020', periods=3, freq='1M')
    crt_index.name = get_common_pk_nm(TIME_SERIES, '1M')
    crt_data = [[2, 4, 6],
                [22, 44, 66],
                [222, 444, 666]]
    crt_col_nms = ['a', 'b', 'c']
    crt_df = pd.DataFrame(data=crt_data,
                          index=crt_index,
                          columns=crt_col_nms)
    crt_ds = DataSet(
        name="test ds + test ds",
        descr="test ds + test ds",
        tag="987654321",
        dtype=TIME_SERIES,
        stype="1M",
        cols=[Col(name='a'), Col(name='b'), Col(name='c')],
        df=crt_df
    )
    assert res_ds == crt_ds


@patch.object(DataSet, 'from_api_call')
def test_reorient(from_api_call):
    """
    Test that we remove the head and tail rows with NaN entries
    when post-processing.
    """
    index = pd.date_range(start='1/1/2020', periods=3, freq='1M')
    data = [[1, 2, 3],
            [11, 22, 33],
            [111, 222, 333]]
    col_nms = ['a', 'b', 'c']
    df = pd.DataFrame(data=data,
                      index=index,
                      columns=col_nms)
    ds = DataSet(
        name="test ds",
        descr="test ds",
        dtype=TIME_SERIES,
        stype="1M",
        df=df,
        orientation=HORIZONTAL,
        cols=[Col(name=nm) for nm in col_nms],
    )
    from_api_call.return_value = ds
    yaml_text = """
    queries:
      - id: 987654321

    post-join:
      orient: vertical
    """
    ds = parse_aql(yaml_text).exec()
    assert ds.orientation == VERTICAL


@patch.object(DataSet, 'from_api_call')
def test_sort(from_api_call):
    """
    Test that we can sort a DataSet.
    """
    index = pd.date_range(start='1/1/2020', periods=3, freq='1M')
    data = [[1, 2, 3],
            [11, 22, 33],
            [111, 222, 333]]
    col_nms = ['a', 'b', 'c']
    df = pd.DataFrame(data=data,
                      index=index,
                      columns=col_nms)
    ds = DataSet(
        name="test ds",
        descr="test ds",
        dtype=TIME_SERIES,
        stype="1M",
        df=df,
        cols=[Col(nm) for nm in col_nms]
    )
    from_api_call.return_value = ds
    yaml_text = f"""
    queries:
      - id: 987654321

    post-join:
      sort: {DESC}
    """
    ds = parse_aql(yaml_text).exec()
    correct_index = pd.date_range(start='1/1/2020', periods=3, freq='1M')
    correct_data = [[1, 2, 3],
            [11, 22, 33],
            [111, 222, 333]]
    correct_col_nms = ['a', 'b', 'c']
    correct_df = pd.DataFrame(data=correct_data,
                              index=correct_index,
                              columns=correct_col_nms
                              ).sort_index(ascending=False)
    correct_ds = DataSet(
        name="test ds",
        descr="test ds",
        dtype=TIME_SERIES,
        stype="1M",
        df=correct_df,
        cols=[Col(nm) for nm in correct_col_nms],
        order=DESC
    )
    assert ds == correct_ds


@patch.object(DataSet, 'from_api_call')
def test_remove_nan_rows(from_api_call):
    """
    Test that we remove the head and tail rows with NaN entries
    when post-processing.
    """
    index = pd.date_range(start='1/1/2020', periods=6, freq='1M')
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
        df=df,
        cols=[Col(name=nm) for nm in col_nms],
    )
    from_api_call.return_value = ds
    yaml_text = """
    queries:
      - id: 987654321

    post-join:
      filter: strip_nan
    """
    ds = parse_aql(yaml_text).exec()
    correct_df = df.copy()[2:-2]
    assert ds.data.equals(correct_df)


@patch.object(DataSet, 'from_api_call')
def test_rename_dataset(from_api_call):
    """
    Test that the AQL query can rename the joined DataSet's name.
    """
    index = pd.date_range(start='1/1/2020', periods=3, freq='1M')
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
        df=df,
        cols=[Col(name=nm) for nm in col_nms],
    )
    from_api_call.return_value = ds
    title = 'I expect that you call me this.'
    yaml_text = f"""
    queries:
      - id: 987654321

    post-join:
      title: {title}
    """
    ds = parse_aql(yaml_text).exec()
    assert ds.name == title


@patch.object(DataSet, 'from_api_call')
def test_transform_from_yearly_to_monthly(from_api_call):
    """
    Test transforming a yearly dataset that spans two years into
    a monthly dataset. Since we have to choose a upsampling method,
    we extrapolate the values to months by forward filling.

    # TODO: Start-Of-Month frequencies (e.g. '1YS') cause errors with
        upsampling. Need to fix.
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
    from_api_call.return_value = ds
    yaml_text = """
    before-queries:
      freq: 1M
    queries:
      - id: 987654321
        cols:
          - name: val
            type: float64
            resample:
              func: ffill
    """
    ds = parse_aql(yaml_text).exec()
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


@patch.object(DataSet, 'from_api_call')
def test_col_formats(from_api_call):
    """
    Test that the AQL query can format the DataSet's columns.
    """
    index = pd.date_range(start='1/1/2020', periods=3, freq='1D')
    index.name = get_common_pk_nm(TIME_SERIES, '1D')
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
    from_api_call.return_value = ds
    yaml_text = """
    before-queries:
      freq: 7D

    queries:
      - id: 987654321
        cols:
          - name: a
            format: ".1%"
          - name: b
            format: ".1%"
          - name: c
            format: ".1%"
    """
    ds = parse_aql(yaml_text).exec()
    correct_data = [
        ['10.0%', '20.0%', '30.0%'],
        ['11.0%', '22.0%', '33.0%'],
        ['11.1%', '22.2%', '33.3%']
    ]
    correct_df = pd.DataFrame(data=correct_data,
                              index=index,
                              columns=col_nms)
    assert ds.data.equals(correct_df)


@patch.object(DataSet, 'from_api_call')
def test_rename_columns(from_api_call):
    """
    Test that the AQL auery can rename the joined DataSet's columns.
    """
    index = pd.date_range(start='1/1/2020', periods=3, freq='1D')
    index.name = get_common_pk_nm(TIME_SERIES, '1D')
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
    from_api_call.return_value = ds
    col_renames = {'a': 'Z', 'b': 'Y', 'c': 'X'}
    yaml_text = """
    before-queries:
      freq: 7D

    queries:
      - id: 987654321
        cols:
          - name: a
            rename: Z
          - name: b
            rename: Y
          - name: c
            rename: X
    """
    ds = parse_aql(yaml_text).exec()
    actual_col_nms = [col.name for col in ds.cols]
    expected_cols = list(col_renames.values())
    assert actual_col_nms == expected_cols


@patch.object(DataSet, 'from_api_call')
def test_downsample_label(from_api_call):
    """
    Test that we can adjust which end of the interval will be serve to label
    the index.
    """
    index = pd.date_range(start='1/1/2020', periods=15, freq='1D')
    index.name = get_common_pk_nm(TIME_SERIES, '1D')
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
    from_api_call.return_value = ds
    yaml_text = """
    before-queries:
      freq: 7D

    queries:
      - id: 987654321
        cols:
          - name: a
            type: Int64
            resample:
              func: sum
              label: right
              closed: right
    """
    ds = parse_aql(yaml_text).exec()
    index = pd.date_range(start='01/01/2020', periods=3, freq='7D')
    data = [1, 2, 3]
    correct_df = pd.DataFrame(index=index,
                              data=data,
                              columns=['a'],
                              dtype='Int64')
    assert ds.data.equals(correct_df)


@patch.object(DataSet, 'from_api_call')
def test_downsample_closure(from_api_call):
    """
    Test that we can adjust which end interval will be closed as we downsample.
    """
    index = pd.date_range(start='1/1/2020', periods=15, freq='1D')
    index.name = get_common_pk_nm(TIME_SERIES, '1D')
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
    from_api_call.return_value = ds
    yaml_text = """
    before-queries:
      freq: 7D
    
    queries:
      - id: 987654321
        cols:
          - name: a
            type: Int64
            resample:
              func: sum
              closed: right
    """
    ds = parse_aql(yaml_text).exec()
    index = pd.date_range(start='12/25/2019', periods=3, freq='7D')
    data = [1, 2, 3]
    correct_df = pd.DataFrame(index=index,
                              data=data,
                              columns=['a'],
                              dtype='Int64')
    assert ds.data.equals(correct_df)


@patch.object(DataSet, 'from_api_call')
def test_index_shift(from_api_call):
    """
    Test adjusting the index by a timedelta.
    """
    index = pd.date_range(start='1/1/2020', periods=3, freq='1D')
    index.name = get_common_pk_nm(TIME_SERIES, '1D')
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
    from_api_call.return_value = ds
    yaml_text = f"""
    queries:
      - id: 987654321
        index: 
          shift: 1D
    """
    ds = parse_aql(yaml_text).exec()
    correct_index = pd.date_range(start='1/2/2020', periods=3, freq='1D')
    correct_data = [['1', '2', '3'],
                    ['11', '22', '33'],
                    ['111', '222', '333']]
    correct_col_nms = ['a', 'b', 'c']
    correct_df = pd.DataFrame(data=correct_data,
                              index=correct_index,
                              columns=correct_col_nms)
    assert ds.data.equals(correct_df)


@patch.object(DataSet, 'from_api_call')
def test_row_filter(from_api_call):
    """
    Test that we can filter rows for the condition where the column equals
    a specified value.
    """
    index = pd.date_range(start='1/1/2020', periods=3, freq='1D')
    index.name = get_common_pk_nm(TIME_SERIES, '1D')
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
    from_api_call.return_value = ds
    yaml_text = f"""
    queries:
      - id: 987654321
        rows:
          - "b == '22'"
    """
    ds = parse_aql(yaml_text).exec()
    correct_index = pd.DatetimeIndex(['1/2/2020'])
    correct_data = [['11', '22', '33']]
    correct_col_nms = ['a', 'b', 'c']
    correct_df = pd.DataFrame(data=correct_data,
                              index=correct_index,
                              columns=correct_col_nms)
    assert ds.data.equals(correct_df)


# It doesn't work for DataSets with more than one column since moving to AQL
# executable. This is because we type each column separately then rejoin them.
# A typed column will lose an entry with untypeable data, but it will come
# back when joined to other columns in the DataSet have an entry for that date.
@pytest.mark.skip("This behavior needs reconsideration.")
@patch.object(DataSet, 'from_api_call')
def test_rows_with_uncastable_data(from_api_call):
    """
    Test that rows with data that can't be cast to the requested type are
    removed from the result DataSet.
    """
    index = pd.date_range(start='1/1/2020', periods=3, freq='1D')
    index.name = get_common_pk_nm(TIME_SERIES, '1D')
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
    from_api_call.return_value = ds
    yaml_text = f"""
    queries:
      - id: 987654321
        cols:
          - name: a
            type: float64
          - name: b
            type: int64
    """
    ds = parse_aql(yaml_text).exec()
    correct_index = pd.DatetimeIndex(['1/1/2020', '1/3/2020'])
    correct_data = [[1.0, 2],
                    [111.0, 222]]
    correct_col_nms = ['a', 'b']
    correct_df = pd.DataFrame(data=correct_data,
                              index=correct_index,
                              columns=correct_col_nms)
    print(f'{ds.data=}')
    print(f'{correct_df=}')
    assert ds.data.equals(correct_df)


@patch.object(DataSet, 'from_api_call')
def test_select_columns(from_api_call):
    """
    Test that the AQL query can select columns to keep in the DataSet
    and exclude the others.
    """
    index = pd.date_range(start='1/1/2020', periods=3, freq='1D')
    index.name = get_common_pk_nm(TIME_SERIES, '1D')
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
    from_api_call.return_value = ds
    yaml_text = f"""
    queries:
      - id: 987654321
        cols:
          - name: a
          - name: c
    """
    ds = parse_aql(yaml_text).exec()
    correct_index = pd.date_range(start='1/1/2020', periods=3, freq='1D')
    correct_data = [[1, 3],
                    [11, 33],
                    [111, 333]]
    correct_col_nms = ['a', 'c']
    correct_df = pd.DataFrame(data=correct_data,
                              index=correct_index,
                              columns=correct_col_nms)
    assert ds.data.equals(correct_df)


@patch.object(DataSet, 'from_api_call')
def test_filter_by_start_date(from_api_call):
    """
    Test that we can filter out rows earlier than the given start date.
    """
    index = pd.date_range(start='2020-01-01', periods=24, freq='1D')
    index.name = get_common_pk_nm(TIME_SERIES, '1D')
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
    from_api_call.return_value = ds
    start = '2020-01-12'
    yaml_text = f"""
    queries:
      - id: 987654321

    post-join:
      start: '{start}'
    """
    ds = parse_aql(yaml_text).exec()
    correct_index = pd.date_range(start=start, periods=13, freq='1D')
    correct_data = [12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24]
    correct_col_nms = ['val']
    correct_df = pd.DataFrame(data=correct_data,
                              index=correct_index,
                              columns=correct_col_nms)
    assert ds.data.equals(correct_df)


@patch.object(DataSet, 'from_api_call')
def test_downsample_origin(from_api_call):
    """
    Test adjusting the origin when downsampling.
    """
    index = pd.date_range(start='2020-01-01', periods=24, freq='1D')
    index.name = get_common_pk_nm(TIME_SERIES, '1D')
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
    from_api_call.return_value = ds
    origin = '2020-01-02'
    yaml_text = f"""
    before-queries:
      freq: 7D
      origin: '{origin}'

    queries:
      - id: 987654321
        cols:
          - name: val
            type: float64
            resample:
              func: mean
    """
    ds = parse_aql(yaml_text).exec()
    correct_index = pd.to_datetime(['2019-12-26', origin, '2020-01-09',
                                    '2020-01-16', '2020-01-23'])
    correct_data = [1.0, 5.0, 12.0, 19.0, 23.5]
    correct_col_nms = ['val']
    correct_df = pd.DataFrame(data=correct_data,
                              index=correct_index,
                              columns=correct_col_nms)
    assert ds.data.equals(correct_df)


@patch.object(DataSet, 'from_api_call')
def test_transform_from_monthly_to_yearly(from_api_call):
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
    df.index.name = get_common_pk_nm(TIME_SERIES, '1D')
    ds = DataSet(name='test',
                 descr='test transform from monthly to yearly',
                 dtype=TIME_SERIES,
                 stype='1D',
                 cols=cols,
                 df=df)
    from_api_call.return_value = ds
    yaml_text = """
    before-queries:
      freq: 2D
    
    queries:
      - id: 987654321
        cols:
          - name: val
            type: float64
            resample:
              func: mean
          - name: val2
            type: float64
            resample:
              func: min
    """
    aql = parse_aql(yaml_text)
    ds = aql.exec()
    correct_index = pd.date_range(start='1/1/2020', periods=2, freq='2D')
    correct_data = [[1.5, 1.0], [3.5, 3.0]]
    correct_col_nms = ['val', 'val2']
    correct_df = pd.DataFrame(data=correct_data,
                              index=correct_index,
                              columns=correct_col_nms)
    assert ds.data.equals(correct_df)


@force_external_calls
def test_yaml_samples(client):
    """
    Parse and execute yaml sample files. Warn about any that fail.
    """
    dir_path = Path(AQL_DIR) / SAMPLES_DIR
    for file in dir_path.glob('*.yaml'):
        aql_prog = parse_aql(file.read_text())
        # TODO: warn if external call fails, fail when our internal logic
        # raises an exception
        try:
            aql_prog.exec()
        except:  # noqa
            warnings.warn(f"AQL query {file.name} failed to execute: "
                          f"{traceback.print_exc()}")


@patch.object(DataSet, 'from_api_call')
def test_aqi_source_id(mock_api_call):
    """
    An empty AQL program should, when executed, return a DataSet without
    any data.
    """
    aql = AQLSourceID(ID, 0)
    aql.exec()
    mock_api_call.assert_called_once_with(0)


@patch.object(DataSet, 'from_api_call')
def test_call_one(mock_api_call):
    """
    Execute program that merely calls one API with no transformation.
    """
    correct_ds = DataSet(
        name='test_call_one',
        descr='test_call_one',
        cols=[Col(name='a'), Col(name='b')],
        df=pd.DataFrame(
            index=pd.date_range(start='1/1/2020', periods=2, freq='1YS'),
            columns=['a', 'b'],
            data=[[1, 2],
                  [3, 4]]
        )
    )
    mock_api_call.return_value = correct_ds

    aql_yaml = """
    consts:
      &NO_CHANGE null

    queries:
      - "id": 15
    """

    aql_prog = parse_aql(aql_yaml)

    ds = aql_prog.exec()
    assert ds == correct_ds


@patch.object(DataSet, 'from_api_call')
def test_join_two(mock_api_call):
    """
    Test that AQL program can join two DataSets w/ no transformation.
    """
    ds1 = DataSet(
        name='ds1',
        descr='ds1',
        dtype=TIME_SERIES,
        stype='1YS',
        cols=[Col(name='a'), Col(name='b')],
        df=pd.DataFrame(
            index=pd.date_range(start='1/1/2020', periods=2, freq='1YS'),
            columns=['a', 'b'],
            data=[[1, 2],
                  [3, 4]]
        )
    )
    ds1.data.index.name = get_common_pk_nm(ds1.dtype, ds1.stype)

    ds2 = DataSet(
        name='ds2',
        descr='ds2',
        dtype=TIME_SERIES,
        stype='1YS',
        cols=[Col(name='c'), Col(name='d')],
        df=pd.DataFrame(
            index=pd.date_range(start='1/1/2020', periods=2, freq='1YS'),
            columns=['c', 'd'],
            data=[['w', 'x'],
                  ['y', 'z']]
        )
    )
    ds2.data.index.name = get_common_pk_nm(ds2.dtype, ds2.stype)
    mock_api_call.side_effect = [ds1, ds2]

    aql_yaml = """
    consts:
      &NO_CHANGE null

    queries:
      - "id": 5
      - "id": 6
    """

    aql_prog = parse_aql(aql_yaml)

    ds = aql_prog.exec()

    correct_ds = DataSet(
        name='ds1 + ds2',
        descr='ds1 + ds2',
        dtype=TIME_SERIES,
        stype='1YS',
        cols=[Col(name='a'), Col(name='b'), Col(name='c'), Col(name='d')],
        df=pd.DataFrame(
            index=pd.date_range(start='1/1/2020', periods=2, freq='1YS'),
            columns=['a', 'b', 'c', 'd'],
            data=[[1, 2, 'w', 'x'],
                  [3, 4, 'y', 'z']]
        )
    )
    assert ds == correct_ds


@patch.object(DataSet, "from_api_call")
def test_row_join(from_api_call):
    """
    Test that we can perform a row join.
    """
    aql = parse_aql("""
    consts:
      &NO_CHANGE null

    queries:
      - id: 0
      - id: 1

    join:
      row-joins:
        - [0, 1]
    """)

    ds1 = DataSet(
        name="ds1",
        descr="first ds",
        tag="0",
        cols=[Col(name='a'), Col(name='b')],
        df=pd.DataFrame(
            columns=['a', 'b'],
            data=[[1, 2], [3, 4]]
        )
    )
    ds2 = DataSet(
        name="ds2",
        descr="second ds",
        tag="1",
        cols=[Col(name='a'), Col(name='b')],
        df=pd.DataFrame(
            columns=['a', 'b'],
            data=[[5, 6], [7, 8]]
        )
    )
    # first call to DataSet.from_api_call will result in the first element of
    # this array. The second call will result in the second DataSet.
    from_api_call.side_effect = [
        ds1, ds2
    ]
    ds = aql.exec()

    correct_ds = DataSet(
        name="ds1 + ds2",
        descr="first ds + second ds",
        cols=[Col(name='a'), Col(name='b')],
        df=pd.DataFrame(
            columns=['a', 'b'],
            data=[[1, 2], [3, 4], [5, 6], [7, 8]]
        )
    )

    assert ds == correct_ds
