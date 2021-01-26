# Copyright © 2021 API MixMaster LLC. All rights reserved.
from unittest.mock import patch

import pytest

from aql.aql_obj import (
    APISec, AQLProg, JoinSec, ColSec, TargetSec
)
from aql.parse import Parser
from source.constants import TIME_SERIES
from source.data_set import DataSet, Col, DEF_DS_NAME, DEF_DS_DESCR


def test_empty_program():
    """
    An empty AQL program should, when executed, return a DataSet without
    any data.
    """
    aql = AQLProg()
    ds = aql.exec()

    assert ds == DataSet(name=DEF_DS_NAME, descr=DEF_DS_DESCR)


def test_single_api_no_trans():
    """
    Test that the execution of an AQL statement can merely call an API
    with no transformation or joining and return a DataSet.
    """
    aql = APISec(api_id="0", col_sec=ColSec())
    ds = aql.exec(target=TargetSec())

    assert type(ds) is DataSet


def test_aql_prog():
    """
    Test that we can run a simple AQL program: join two DataSets.
    """
    aql = AQLProg(
        sources=[APISec(api_id='0', col_sec=ColSec()),
                 APISec(api_id='0', col_sec=ColSec())],
        join=JoinSec())
    ds = aql.exec()

    assert type(ds) is DataSet


@pytest.mark.skip("Skip this test until new parser is in place.")
@patch.object(DataSet, 'from_api_call')
def test_renames(mock_api_call):
    """
    Test that we can rename a DataSet's columns.
    """
    mock_api_call.return_value = DataSet(
        name='test',
        descr='test descr',
        dtype=TIME_SERIES,
        stype='1D',
        cols=[
            Col(name='col_1'),
            Col(name='col_2')
        ]
    )

    query = """
    APIs:
      "0":
        cols:
          - names: [col_1, col_2]
            rename:
              col_1: new_name_1
              col_2: new_name_2
    """

    aql = Parser(query).parse()
    ds = aql.exec()

    assert ds.cols
