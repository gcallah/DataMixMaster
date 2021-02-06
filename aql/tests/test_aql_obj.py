# Copyright © 2021 API MixMaster LLC. All rights reserved.
from unittest.mock import patch

import pandas as pd

from aql.aql_obj import AQLSourceID
from aql.parse.parse_prog import parse_aql
from source.data_set import DataSet, Col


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
        df=pd.DataFrame()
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
