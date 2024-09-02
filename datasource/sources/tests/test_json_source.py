import pytest
from unittest.mock import patch

from test_common.patch_locs import CAT_EXISTS

import datasource.data_source as dsrc
import datasource.sources.json_source as jsrc


@patch(CAT_EXISTS, return_value=True)
def test_json_init(mock_cat_exists):
    my_json = dsrc.GOOD_DSRC_JSON.copy()
    new_jsrc = jsrc.JsonSource(my_json)
    assert isinstance(new_jsrc, jsrc.JsonSource)


@patch(CAT_EXISTS, return_value=True)
def test_json_from_json(mock_cat_exists):
    new_jsrc = jsrc.JsonSource.from_json(dsrc.GOOD_DSRC_JSON)
    assert isinstance(new_jsrc, jsrc.JsonSource)
