# Copyright 2020, 2021, 2022 API MixMaster LLC. All rights reserved.

"""
This file contains the tests for csv_file.py.
"""
import pytest

from datasource.data_source import DATA
import datasource.sources.csv_file as csvf


def test_init_csv_file():
    new_csvf = csvf.CsvFileSource(csvf.GOOD_CSV_JSON)
    assert isinstance(new_csvf, csvf.CsvFileSource)


def test_bad_init_csv_file():
    bad_csv_json = csvf.GOOD_CSV_JSON
    del csvf.GOOD_CSV_JSON[DATA]
    with pytest.raises(KeyError):
        new_csvf = csvf.CsvFileSource(bad_csv_json)
