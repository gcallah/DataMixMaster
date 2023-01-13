from copy import deepcopy
import pytest

import data.time_series as ts

TEST_TS_NAME = 'daily_silver_prices'
BAD_TS_NAME = 'Surely not a time series name!'

TEST_TS = {
    ts.NAME: TEST_TS_NAME,
    ts.FREQ: '1M',
    ts.DATA_TYPE: 'price',
    ts.COL_HDRS: ['Date', 'Price'],
    ts.DATA: {'2022-01-01': 34.56, '2022-01-02': 34.56},
}


@pytest.fixture(scope='function')
def new_ts_data():
    return deepcopy(TEST_TS)


def test_fetch_time_series():
    rec = ts.fetch_time_series(TEST_TS_NAME)
    assert rec is not None


def test_time_series_exists():
    assert ts.time_series_exists(TEST_TS_NAME)


def test_time_series_not_exists():
    assert not ts.time_series_exists(BAD_TS_NAME)


def test_create_dup_time_series(new_ts_data):
    with pytest.raises(ValueError):
        ts.create_time_series(new_ts_data)


def test_create_missing_fld_time_series(new_ts_data):
    """
    Test that we fail if any required field is missing.
    """
    for fld_nm in ts.REQ_FLDS:
        del new_ts_data[fld_nm]
        with pytest.raises(ValueError):
            ts.create_time_series(new_ts_data)
        new_ts_data[fld_nm] = 'any old value'
