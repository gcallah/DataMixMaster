import pytest
from unittest.mock import patch

import datasource.data_source as dsrc
import datasource.sources.json_source as jsrc


@patch('datasource.data_source.DataSource._validate_flds', return_value=None)
def test_json_init(mock_validate):
    my_json = dsrc.GOOD_DSRC_JSON.copy()
    new_jsrc = jsrc.JsonSource(my_json)
    assert isinstance(new_jsrc, jsrc.JsonSource)


@patch('datasource.data_source.DataSource._validate_flds', return_value=None)
def test_json_from_json(mock_validate):
    new_jsrc = jsrc.JsonSource.from_json(dsrc.GOOD_DSRC_JSON)
    assert isinstance(new_jsrc, jsrc.JsonSource)
