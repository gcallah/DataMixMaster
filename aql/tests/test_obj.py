# Copyright © 2021 API MixMaster LLC. All rights reserved.

import os
import traceback
import warnings
from pathlib import Path
from unittest.mock import patch

import pandas as pd
import pytest

from aql.obj import AQLSourceID
from aql.parse import parse_aql, ID
from source.constants import TIME_SERIES
from source.data_set import DataSet, Col
from source.key.name import get_common_pk_nm
from source.tests.decorators import force_external_calls

AQL_DIR = os.getenv("AQL_DIR", default="aql")
SAMPLES_DIR = "yaml_samples"


# It doesn't work for DataSets with more than one column since moving to AQL
# executable. This is because we type each column separately then rejoin them.
# A typed column will lose an entry with untypeable data, but it will come
# back when joined to other columns in the DataSet have an entry for that date.
@pytest.mark.skip("This behavior needs reconsideration.")
@patch.object(DataSet, 'from_api_call')
def test_rows_with_uncastible_data(from_api_call):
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
    Test that the Spec can select columns to keep in the DataSet and exclude
    the others.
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

