# Copyright © 2021 API MixMaster LLC. All rights reserved.

import pytest

from aql.aql_obj import AQLObj, APIStmt
from source.data_set import DataSet


def test_init_mere_AQLObj():
    """
    Test init AQLObj with no arguments.
    """
    aql = AQLObj()
    with pytest.raises(NotImplementedError):
        aql.exec()


def test_single_api_no_trans():
    """
    Test that the execution of an AQL statement can merely call an API
    with no transformation or joining and return a DataSet.
    """
    aql = APIStmt(api_id="0")
    ds = aql.exec()

    assert type(ds) is DataSet
