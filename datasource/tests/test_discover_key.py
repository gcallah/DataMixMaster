from copy import deepcopy

import pytest
import pandas as pd

import datasource.dtype as dtyp
import datasource.stype as styp
import datasource.data_frame as dfr
import datasource.data_series as dsrs
import datasource.discover_key as disc
import datasource.parse_resp as prsp


def test_discover_succeed():
    """
    TEST_RESP_JSON is insufficient to discover a key.
    But if we add dtype and stype...
    """
    metadata = prsp.TEST_RESP_JSON.copy()
    metadata[dtyp.DTYPE] = dtyp.TIME_SERIES
    metadata[styp.STYPE] = styp.MONTHLY
    my_df = deepcopy(dfr.TEST_PD_DF)
    ret = disc.discover(metadata, my_df)
    assert isinstance(ret, pd.DataFrame)


def test_discover_fail():
    """
    TEST_RESP_JSON is insufficient to discover a key.
    """
    my_df = deepcopy(dfr.TEST_PD_DF)
    with pytest.raises(Exception):
        ret = disc.discover(prsp.TEST_RESP_JSON, my_df)


def test_set_pk():
    my_df = deepcopy(dfr.TEST_PD_DF)
    ret = disc.set_pk(dtyp.TIME_SERIES, styp.MONTHLY, my_df)
    assert isinstance(ret, pd.DataFrame)


def test_find_pk():
    my_df = deepcopy(dfr.TEST_PD_DF)
    ret = disc.find_pk(dtyp.TIME_SERIES, styp.MONTHLY, my_df)
    assert isinstance(ret, str)


def test_parse_period_code():
    assert disc.parse_period_code("7D") == (7, "D")
    # 'm' should be converted to upper
    assert disc.parse_period_code("3m") == (3, "M")


def test_is_unique():
    assert disc.is_unique(dsrs.TEST_SERIES)


def test_time_series_dist():
    assert isinstance(disc.time_series_dist(styp.MONTHLY,
                                            dsrs.TEST_SERIES), float)
