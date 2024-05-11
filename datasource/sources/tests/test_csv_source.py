from unittest.mock import patch
import pytest

import datasource.data_source as dsrc
import datasource.sources.csv_source as csrc

bad_json = dsrc.GOOD_DSRC_JSON.copy()
bad_json[csrc.HDR_LINE_NO] = {}  # any non-int will do!


@patch('datasource.data_source.DataSource._validate_flds', return_value=None)
def test_csv_init(mock_validate):
    my_json = dsrc.GOOD_DSRC_JSON.copy()
    my_json[csrc.HDR_LINE_NO] = 4  # any int will do!
    new_csrc = csrc.CsvSource(my_json)
    assert isinstance(new_csrc, csrc.CsvSource)


@patch('datasource.data_source.DataSource._validate_flds', return_value=None)
def test_csv_bad_init(mock_validate):
    with pytest.raises(TypeError):
        new_csrc = csrc.CsvSource(bad_json)


@patch('datasource.data_source.DataSource._validate_flds', return_value=None)
def test_csv_from_json(mock_validate):
    new_csrc = csrc.CsvSource.from_json(dsrc.GOOD_DSRC_JSON)
    assert isinstance(new_csrc, csrc.CsvSource)


@patch('datasource.data_source.DataSource._validate_flds', return_value=None)
def test_csv_bad_from_json(mock_validate):
    with pytest.raises(TypeError):
        new_csrc = csrc.CsvSource.from_json(bad_json)
