# Copyright 2020, 2021, 2022 API MixMaster LLC. All rights reserved.

"""
This file contains the tests for csv_file.py.
"""
import datasource.csv_file as csvf


def test_constructor():
    new_csvf = csvf.CsvFileSource(csvf.GOOD_CSV, csvf.GOOD_CSV_JSON)
