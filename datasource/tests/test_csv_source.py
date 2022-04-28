import pytest

import datasource.csv_source as csrc
import datasource.data_source as dsrc
from datasource.tests.test_data_source import GOOD_DSRC_JSON

def test_csv_from_json():
    my_json = GOOD_DSRC_JSON.copy()
    my_json[csrc.HDR_LINE_NO] = 4  # any int will do![csrc.
    new_csrc = csrc.CsvSource(my_json)
    assert isinstance(new_csrc, csrc.CsvSource)


def test_csv_from_bad_json():
    with pytest.raises(TypeError):
        my_json = GOOD_DSRC_JSON.copy()
        my_json[csrc.HDR_LINE_NO] = {}  # any non-int will do![csrc.
        new_csrc = csrc.CsvSource(my_json)
