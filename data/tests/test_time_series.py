from copy import deepcopy
import json
import pytest

from common.utils import is_valid_json

import data.time_series as ts
import data.data_fmts as dfmt
import data.domain as dom
import data.freq as frq

TEST_TS_NAME = 'test_tseries_name'
BAD_TS_NAME = 'Surely not a time series name!'

TEST_TS = {
    ts.NAME: TEST_TS_NAME,
    ts.TITLE: 'A time series',
    ts.FREQ: frq.MONTHLY,
    ts.DATA_TYPE: dom.PRICE,
    ts.COL_HDRS: ['Date', 'Price'],
    ts.DATA: [{'2022-01-01': 34.56}, {'2022-01-02': 34.56}],
}


@pytest.fixture(scope='function')
def new_ts_data():
    return deepcopy(TEST_TS)


@pytest.fixture(scope='function')
def new_tseries():
    ts.create_time_series(deepcopy(TEST_TS))


@pytest.fixture(scope='function')
def temp_tseries():
    ts.create_time_series(deepcopy(TEST_TS))
    yield
    ts.del_time_series(TEST_TS_NAME)


def test_del_time_series(new_tseries):
    ts.del_time_series(TEST_TS_NAME)
    assert not ts.time_series_exists(TEST_TS_NAME)


def test_fetch_time_series_json(temp_tseries):
    rec = ts.fetch_time_series(TEST_TS_NAME, fmt=dfmt.JSON)
    assert rec is not None
    assert is_valid_json(rec)


def test_fetch_time_series_csv(temp_tseries):
    rec = ts.fetch_time_series(TEST_TS_NAME, fmt=dfmt.CSV)
    assert rec is not None
    assert isinstance(rec, str)


def test_fetch_time_series_bad_fmt(temp_tseries):
    with pytest.raises(ValueError):
        ts.fetch_time_series(TEST_TS_NAME, fmt='NOT A FORMAT!')


def test_time_series_exists(temp_tseries):
    assert ts.time_series_exists(TEST_TS_NAME)


def test_time_series_not_exists():
    assert not ts.time_series_exists(BAD_TS_NAME)


def test_create_time_series(new_ts_data):
    assert ts.create_time_series(new_ts_data) is not None
    ts.del_time_series(TEST_TS_NAME)


def test_create_dup_time_series(new_ts_data, temp_tseries):
    with pytest.raises(ValueError):
        ts.create_time_series(new_ts_data)


def test_create_bad_freq_time_series(new_ts_data):
    new_ts_data[ts.FREQ] = 'a very, very bad frequency'
    with pytest.raises(ValueError):
        ts.create_time_series(new_ts_data)


def test_create_bad_data_type_time_series(new_ts_data):
    new_ts_data[ts.DATA_TYPE] = 'a very, very bad data type'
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
