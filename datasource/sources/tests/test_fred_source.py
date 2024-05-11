from unittest.mock import patch
import pytest

import datasource.sources.fred_source as fsrc


@patch('datasource.data_source.DataSource._validate_flds', return_value=None)
def test_good_fsrc_init(mock_validate):
    new_fs = fsrc.FredSource(fsrc.GOOD_FRED_JSON)
    assert isinstance(new_fs, fsrc.FredSource)


@patch('datasource.data_source.DataSource._validate_flds', side_effect=KeyError)
def test_bad_fsrc_no_series_id(mock_validate):
    bad_fred_json = fsrc.GOOD_FRED_JSON.copy()
    del bad_fred_json[fsrc.SERIES_ID]
    with pytest.raises(KeyError):
        new_fs = fsrc.FredSource(bad_fred_json)
