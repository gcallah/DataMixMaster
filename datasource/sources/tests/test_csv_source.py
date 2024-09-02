from unittest.mock import patch
from test_common.patch_locs import CAT_EXISTS
import pytest

import datasource.data_source as dsrc
import datasource.sources.csv_source as csrc

bad_json = dsrc.GOOD_DSRC_JSON.copy()
bad_json[csrc.HDR_LINE_NO] = {}  # any non-int will do!


@patch(CAT_EXISTS, return_value=True)
def test_csv_init(mock_cat_exists):
    my_json = dsrc.GOOD_DSRC_JSON.copy()
    my_json[csrc.HDR_LINE_NO] = 4  # any int will do!
    new_csrc = csrc.CsvSource(my_json)
    assert isinstance(new_csrc, csrc.CsvSource)


@patch(CAT_EXISTS, return_value=True)
def test_csv_bad_init(mock_cat_exists):
    with pytest.raises(TypeError):
        new_csrc = csrc.CsvSource(bad_json)


@patch(CAT_EXISTS, return_value=True)
def test_csv_from_json(mock_cat_exists):
    new_csrc = csrc.CsvSource.from_json(dsrc.GOOD_DSRC_JSON)
    assert isinstance(new_csrc, csrc.CsvSource)


@patch(CAT_EXISTS, return_value=True)
def test_csv_bad_from_json(mock_cat_exists):
    with pytest.raises(TypeError):
        new_csrc = csrc.CsvSource.from_json(bad_json)
