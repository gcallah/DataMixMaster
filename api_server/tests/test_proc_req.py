# Copyright © 2020 API MixMaster LLC. All rights reserved.

from unittest.mock import patch
import pytest

import common.params as cp

import data.freq as frq

import report.data_set as ds

import api_server.proc_req as preq

KOUKOU_API = 'CSVURL1576134195'
MD_VAL = 'REMOVE'


@patch('aql.aql_prog.AQLProg.exec', return_value=ds.TEST_DS1)
def test_fetch_ds(mock_exec):
    dsrc_ids = [KOUKOU_API]
    res = preq.fetch_ds(dsrc_ids,
                        'Title',
                        MD_VAL,
                        frq.get_default())
    assert isinstance(res, ds.DataSet)


def test_add_params():
    """
    If we add a param to tree, the tree should contain param!
    """
    dsrc_ids = [KOUKOU_API]
    preq.add_params(preq.TEST_TREE,
                    dsrc_ids,
                    'Title',
                    MD_VAL,
                    preq.TEST_FREQ)
    assert preq.TEST_TREE.contains(preq.FREQ)
