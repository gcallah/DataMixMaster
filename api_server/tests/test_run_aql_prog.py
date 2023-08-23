# Copyright © 2020 API MixMaster LLC. All rights reserved.

from unittest.mock import patch
import pytest

import data.freq as frq

import report.data_set as ds

import api_server.run_aql_prog as rap

KOUKOU_API = 'CSVURL1576134195'
MD_VAL = 'REMOVE'


@patch('aql.aql_prog.AQLProg.exec', return_value=ds.TEST_DS1)
def test_run_aql_prog(mock_exec):
    dsrc_ids = [KOUKOU_API]
    res = rap.run_aql_prog(dsrc_ids,
                           'Title',
                           MD_VAL,
                           frq.get_default())
    assert isinstance(res, ds.DataSet)


def test_add_params():
    """
    If we add a param to tree, the tree should contain param!
    """
    dsrc_ids = [KOUKOU_API]
    rap.add_params(rap.TEST_TREE,
                   dsrc_ids,
                   'Title',
                   MD_VAL,
                   rap.TEST_FREQ)
    assert rap.TEST_TREE.contains(rap.FREQ)
