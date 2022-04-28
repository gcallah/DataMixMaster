import pytest

import datasource.csv_source as csrc
import datasource.data_source as dsrc
from datasource.tests.test_data_source import GOOD_DSRC_JSON

bad_json = GOOD_DSRC_JSON.copy()
bad_json[csrc.HDR_LINE_NO] = {}  # any non-int will do!


def test_csv_init():
    my_json = GOOD_DSRC_JSON.copy()
    my_json[csrc.HDR_LINE_NO] = 4  # any int will do![csrc.
    new_csrc = csrc.CsvSource(my_json)
    assert isinstance(new_csrc, csrc.CsvSource)


def test_csv_bad_init():
    with pytest.raises(TypeError):
        new_csrc = csrc.CsvSource(bad_json)


def test_csv_from_json():
    new_csrc = csrc.CsvSource.from_json(GOOD_DSRC_JSON)
    assert isinstance(new_csrc, csrc.CsvSource)


def test_csv_bad_from_json():
    with pytest.raises(TypeError):
        new_csrc = csrc.CsvSource.from_json(bad_json)
    
