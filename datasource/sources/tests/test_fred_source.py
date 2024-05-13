from unittest.mock import patch
import pytest

import datasource.sources.fred_source as fsrc


@patch('api_data.cat_query.exists', return_value=True)
def test_good_fsrc_init(mock_cat_exists):
    new_fs = fsrc.FredSource(fsrc.GOOD_FRED_JSON)
    assert isinstance(new_fs, fsrc.FredSource)


@patch('api_data.cat_query.exists', return_value=True)
def test_bad_fsrc_no_series_id(mock_cat_exists):
    bad_fred_json = fsrc.GOOD_FRED_JSON.copy()
    del bad_fred_json[fsrc.SERIES_ID]
    with pytest.raises(KeyError):
        new_fs = fsrc.FredSource(bad_fred_json)
