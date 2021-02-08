# Copyright © 2021 API MixMaster LLC. All rights reserved.
from unittest.mock import patch

import pandas as pd

from aql.obj.query import AQLSourceID
from aql.parse.parse_prog import parse_aql
from source.constants import TIME_SERIES
from source.data_set import DataSet, Col
from source.key.name import get_common_pk_nm


@patch.object(DataSet, 'from_api_call')
def test_aqi_source_id(mock_api_call):
    """
    An empty AQL program should, when executed, return a DataSet without
    any data.
    """
    aql = AQLSourceID(name=0)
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
