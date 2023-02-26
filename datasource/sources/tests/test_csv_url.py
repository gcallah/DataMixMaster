
"""
Tests for the csv_url module.
It deals with fetching CSV data from a URL.
"""
from copy import deepcopy
import pytest

import datasource.data_source as dsrc
import datasource.sources.csv_url as csvu


@pytest.fixture(scope='function')
def new_csv_data():
    return deepcopy(csvu.GOOD_CSV_JSON)


def test_init_csv_url(new_csv_data):
    new_csvu = csvu.CsvUrlSource(new_csv_data)
    assert isinstance(new_csvu, csvu.CsvUrlSource)


def test_init_csv_missing_url(new_csv_data):
    del new_csv_data[dsrc.URL]
    with pytest.raises(KeyError):
        csvu.CsvUrlSource(new_csv_data)


def test_init_csv_missing_pk_nm(new_csv_data):
    del new_csv_data[csvu.PK_NM]
    with pytest.raises(KeyError):
        csvu.CsvUrlSource(new_csv_data)


def test_init_csv_missing_pk_fmt(new_csv_data):
    del new_csv_data[csvu.PK_FMT]
    with pytest.raises(KeyError):
        csvu.CsvUrlSource(new_csv_data)


def test_bad_init_csv_url(new_csv_data):
    del new_csv_data[dsrc.NAME]
    with pytest.raises(KeyError):
        new_csvu = csvu.CsvUrlSource(new_csv_data)


def test_get_form_flds():
    assert isinstance(csvu.get_form_flds(), list)
