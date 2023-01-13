import pytest

import data.time_series as ts

TEST_TS_NAME = 'daily_silver_prices'

def test_fetch_time_series():
    rec = ts.fetch_time_series(TEST_TS_NAME)
    assert rec is not None
