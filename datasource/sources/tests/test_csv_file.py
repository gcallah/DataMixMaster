# Copyright 2020, 2021, 2022 API MixMaster LLC. All rights reserved.

"""
This file contains the tests for csv_file.py.
"""
from copy import deepcopy
from unittest.mock import patch

import pytest

from common.api_consts import DATA
from common.constants import SUCCESS
from common.utils import is_valid_json

import datasource.sources.csv_file as csvf


@patch('datasource.data_repos.data_repo.cat_exists', return_value=True)
def get_csv_file_src(csv_json, mock_cat_exists):
    return csvf.CsvFileSource(csv_json)


@pytest.fixture(scope='function')
def good_csv():
    return deepcopy(csvf.GOOD_CSV_JSON)


@pytest.fixture(scope='function')
def a_csv_file():
    return get_csv_file_src(csvf.GOOD_CSV_JSON)


@patch('datasource.data_repos.data_repo.cat_exists', return_value=True)
def test_init_csv_file(mock_cat_exists, good_csv):
    new_csvf = csvf.CsvFileSource(good_csv)
    assert isinstance(new_csvf, csvf.CsvFileSource)


@patch('datasource.data_repos.data_repo.cat_exists', return_value=True)
def test_bad_data_init_csv_file(mock_cat_exists, good_csv):
    bad_csv_json = good_csv
    del bad_csv_json[DATA]
    with pytest.raises(KeyError):
        new_csvf = csvf.CsvFileSource(bad_csv_json)


@patch('datasource.data_repos.data_repo.cat_exists', return_value=True)
def test_bad_line_no_init_csv_file(mock_cat_exists, good_csv):
    bad_csv_json = good_csv
    del bad_csv_json[csvf.HDR_LINE_NO]
    with pytest.raises(KeyError):
        new_csvf = csvf.CsvFileSource(bad_csv_json)


@patch('datasource.data_repos.data_repo.cat_exists', return_value=True)
def test_csv_file_to_json(mock_cat_exists, a_csv_file):
    assert is_valid_json(a_csv_file.to_json())


@patch('datasource.data_repos.data_repo.cat_exists', return_value=True)
def test_csv_file_to_db_no_permission(mock_cat_exists, a_csv_file):
    with pytest.raises(ValueError):
        a_csv_file.to_db('A bad passphrase', 'Some user')


@patch("data.auth.phrase_ok", return_value=True, autospec=True)
def test_csv_file_to_db_permission(mock_phrase_ok, a_csv_file):
    assert a_csv_file.to_db('A good passphrase', 'A good user') == SUCCESS


def test_get_data(a_csv_file):
    assert is_valid_json(a_csv_file.get_data())


def test_populate(a_csv_file):
    assert is_valid_json(a_csv_file.populate())


def test_is_temp_data(a_csv_file):
    assert a_csv_file.is_temp_data()


def test_get_form_flds():
    assert isinstance(csvf.get_form_flds(), list)
