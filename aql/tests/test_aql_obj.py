# Copyright © 2021 API MixMaster LLC. All rights reserved.
from unittest.mock import patch

from aql.aql_obj import AQLSourceID
from source.data_set import DataSet


@patch.object(DataSet, 'from_api_call')
def test_aqi_source_id(mock_api_call):
    """
    An empty AQL program should, when executed, return a DataSet without
    any data.
    """
    aql = AQLSourceID(name=0)
    aql.exec()
    mock_api_call.assert_called_once_with(0)
