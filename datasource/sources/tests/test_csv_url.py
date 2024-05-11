
"""
Tests for the csv_url module.
It deals with fetching CSV data from a URL.
"""
from copy import deepcopy
from unittest.mock import patch
import pytest

import datasource.data_source as dsrc
import datasource.sources.csv_url as csvu


@pytest.fixture(scope='function')
def new_csv_data():
    return deepcopy(csvu.GOOD_CSV_JSON)


@patch('datasource.data_source.DataSource._validate_flds', return_value=None)
def test_init_csv_url(mock_validate, new_csv_data):
    new_csvu = csvu.CsvUrlSource(new_csv_data)
    assert isinstance(new_csvu, csvu.CsvUrlSource)


@patch('datasource.data_source.DataSource._validate_flds', return_value=None)
def test_init_csv_missing_url(mock_validate, new_csv_data):
    del new_csv_data[dsrc.URL]
    with pytest.raises(KeyError):
        csvu.CsvUrlSource(new_csv_data)


@patch('datasource.data_source.DataSource._validate_flds', return_value=None)
def test_init_csv_missing_pk_nm(mock_validate, new_csv_data):
    del new_csv_data[csvu.PK_NM]
    with pytest.raises(KeyError):
        csvu.CsvUrlSource(new_csv_data)


@patch('datasource.data_source.DataSource._validate_flds', return_value=None)
def test_init_csv_missing_pk_fmt(mock_validate, new_csv_data):
    del new_csv_data[csvu.PK_FMT]
    with pytest.raises(KeyError):
        csvu.CsvUrlSource(new_csv_data)


@patch('datasource.data_source.DataSource._validate_flds', side_effect=KeyError())
def test_bad_init_csv_url(mock_validate, new_csv_data):
    del new_csv_data[dsrc.NAME]
    with pytest.raises(KeyError):
        new_csvu = csvu.CsvUrlSource(new_csv_data)


def test_get_form_flds():
    assert isinstance(csvu.get_form_flds(), list)
