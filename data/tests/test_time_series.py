import pytest

import data.time_series as ts

TEST_TS_NAME = 'daily_silver_prices'
BAD_TS_NAME = 'Surely not a time series name!'

TEST_TS = {ts.NAME: TEST_TS_NAME}


def test_fetch_time_series():
    rec = ts.fetch_time_series(TEST_TS_NAME)
    assert rec is not None


def test_time_series_exists():
    assert ts.time_series_exists(TEST_TS_NAME)


def test_time_series_not_exists():
    assert not ts.time_series_exists(BAD_TS_NAME)


def test_create_dup_time_series():
    with pytest.raises(ValueError):
        ts.create_time_series(TEST_TS)

