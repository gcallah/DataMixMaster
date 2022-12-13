import pytest

import datasource.data_source as dsrc
import datasource.sources.csv_source as csrc

bad_json = dsrc.GOOD_DSRC_JSON.copy()
bad_json[csrc.HDR_LINE_NO] = {}  # any non-int will do!


def test_csv_init():
    my_json = dsrc.GOOD_DSRC_JSON.copy()
    my_json[csrc.HDR_LINE_NO] = 4  # any int will do!
    new_csrc = csrc.CsvSource(my_json)
    assert isinstance(new_csrc, csrc.CsvSource)


def test_csv_bad_init():
    with pytest.raises(TypeError):
        new_csrc = csrc.CsvSource(bad_json)


def test_csv_from_json():
    new_csrc = csrc.CsvSource.from_json(dsrc.GOOD_DSRC_JSON)
    assert isinstance(new_csrc, csrc.CsvSource)


def test_csv_bad_from_json():
    with pytest.raises(TypeError):
        new_csrc = csrc.CsvSource.from_json(bad_json)
