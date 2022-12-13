import pytest

import datasource.sources.fred_source as fsrc


def test_good_fsrc_init():
    new_fs = fsrc.FredSource(fsrc.GOOD_FRED_JSON)
    assert isinstance(new_fs, fsrc.FredSource)


def test_bad_fsrc_no_series_id():
    bad_fred_json = fsrc.GOOD_FRED_JSON.copy()
    del bad_fred_json[fsrc.SERIES_ID]
    with pytest.raises(KeyError):
        new_fs = fsrc.FredSource(bad_fred_json)
