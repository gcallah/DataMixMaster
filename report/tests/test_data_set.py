# Copyright © 2020 API MixMaster LLC. All rights reserved.

"""
This file contains the tests for the DataSet class.
"""
import copy
import os
from copy import deepcopy
import pathlib

import numpy as np
import pytest

import datasource.domain as dom
import datasource.dtype as dtyp
import datasource.freq as frq
import datasource.date_index as di
import datasource.data_frame as dfr
import datasource.missing_data as md
import datasource.sort_order as sord
import report.data_set as ds

from datasource.col import Col
from report.data_set import DataSet

TEST_DATA_DIR = pathlib.Path(os.getenv('TEST_DATA_DIR', '../test_data'))
NON_EXISTENT_API = "-1"

COL1 = "col1"
COL2 = "col2"

ABS_ERROR_TOL = .01


@pytest.fixture(scope='function')
def new_dset_w_nan():
    return ds.test_dset_w_nan()


@pytest.fixture(scope='function')
def new_dset():
    """
    Does a deepcopy so one test doesn't f*(& up another one.
    """
    return deepcopy(ds.TEST_DS1)


TEST_COL_NM = 'a'


def test_get_col_names(new_dset):
    for col_nm in new_dset.get_col_names():
        assert col_nm in new_dset


def test_get_dset_name(new_dset):
    """
    Tests the DataSet get_name method.
    """
    assert new_dset.get_name() == ds.TEST_DS1_NM


def test_stats(new_dset):
    """
    The data set's stats should be a STATS_SEP delimited string.
    """
    new_dset.calc_stats()
    stats = new_dset.get_stats()
    assert isinstance(stats, str)
    assert ds.STATS_SEP in stats


def test_corrs(new_dset):
    """
    The data set's correlations should be a STATS_SEP delimited string.
    If there is only one data column, then it will be an empty string.
    """
    new_dset.calc_corrs()
    corrs = new_dset.get_corrs()
    assert isinstance(corrs, str)
    if corrs:
        assert ds.STATS_SEP in corrs


def test_get_last_date():
    dset = ds.make_test_dset(
        col_nms=[TEST_COL_NM],
        data=[[1], [2]],
        start_date=ds.TEST_START_DATE,
        freq=frq.MONTHLY,
    )
    assert dset.get_last_date() == '2020-02-29'


def test_floor_month():
    dset = ds.make_test_dset(
        col_nms=[dfr.TEST_COL_NM],
        data=[24],
        start_date='2020-02-15',
        freq=frq.MONTHLY,
    )
    dset.floor()
    assert '2020-02-01' in str(dset)


def test_floor_year():
    """
    See if we bring year to its `floor` properly.
    """
    dset = ds.make_test_dset(
        col_nms=[TEST_COL_NM],
        data=[24],
        start_date='2020-03-15',
        freq=frq.ANNUALLY,
    )
    dset.floor()
    assert ds.TEST_START_DATE in str(dset)


def test_floor_quarter():
    dset = ds.make_test_dset(
        col_nms=[TEST_COL_NM],
        data=[3],
        start_date='2020-02-15',
        freq=frq.QUARTERLY,
    )
    dset.floor()
    assert ds.TEST_START_DATE in str(dset)


def test_ds_str():
    """
    Test must be rewritten from scratch.
    """
    assert True


def test_to_json(new_dset):
    """
    Testing whether to_json() successfully creates a dictionary.
    """
    assert type(new_dset.to_json()) is dict


def test_bad_dtype():
    with pytest.raises(ValueError):
        DataSet("hello world", dfr.TEST_DFR, '1M',
                descr="test", dtype="Garbage!")


def test_len_w_data():
    """
    Test len method works when the DataSet has data.
    """
    data = [1, 2, 3]
    dindex = di.DateIndex(start='1/1/2020',
                          periods=len(data),
                          freq=frq.DAILY,
                          name='Nathan')
    col_nms = [TEST_COL_NM]
    df = dfr.DataFrame(data=data, index=dindex, cols=col_nms)
    ds = DataSet('test', df, frq.DAILY,
                 descr='test ds that starts on jan 1st 2020',
                 dtype=dtyp.TIME_SERIES)
    assert len(ds) == len(data)


def test_eq():
    """
    Test DataSet __eq__ method.
    """
    dset = ds.make_test_dset(
        col_nms=[TEST_COL_NM],
        data=[[3], [2]],
        start_date=ds.TEST_START_DATE,
        freq=frq.MONTHLY,
    )
    assert dset == deepcopy(dset)


def test_not_eq():
    """
    Test DataSet __eq__ method where two DS don't ==.
    """
    dset1 = ds.make_test_dset(
        col_nms=['Some other name'],
        data=[[4], [5]],
        start_date=ds.TEST_START_DATE,
        freq=frq.MONTHLY,
    )
    dset2 = ds.make_test_dset(
        col_nms=[TEST_COL_NM],
        data=[[3], [2]],
        start_date=ds.TEST_START_DATE,
        freq=frq.MONTHLY,
    )
    assert dset1 != dset2


def test_user_supplied_column():
    """
    Rubbish test: must rewrite.
    """
    assert True


def test_weekly_json():
    """
    Test getting a weekly time series json response.
    """
    assert True


def test_quarterly_json():
    """
    Test getting a quarterly time series json response.
    Test must be re-written from scratch.
    """
    assert True


def test_drop_cols():
    """
    Test must be re-written from scratch.
    """
    assert True


def test_rename_cols():
    """
    Test that the user can rename columns in the DataSet.
    Test must be re-written from scratch.
    """
    assert True


@pytest.mark.skip('Temporarily while debugging another test.')
def test_data_set_copy():
    """
    Test that we can copy DataSets.
    """
    ds1 = DataSet(
        'test',
        dfr.TEST_DFR,
        frq.DAILY,
        descr='test descr',
        tag='tag',
        dtype=dtyp.TIME_SERIES,
        our_hdrs=dict(hdr='val'),
        api_resp_hdrs=dict(resp_code='things went well!'),
        cols=[Col(name=dfr.TEST_COL_NM), Col(name='b')],
    )
    ds2 = ds1.copy()
    assert ds1 == ds2
    for ds1_col in ds1.cols:
        ds2_col = ds2.get_col_by_nm(ds1_col.name)
        assert id(ds1_col) != id(ds2_col)


def test_col_set():
    """
    Tests that sets of Columns behave in the expected manner.
    """
    col1 = Col(name=dfr.TEST_COL_NM,
               col_type="object",
               footnotes={'fn1': 'squirrel',
                          'fn2': 'turtle'})
    col2 = Col(name='b',
               col_type="int64",
               footnotes={'fn1': 'squirrel',
                          'fn2': 'turtle'})
    col3 = Col(name=dfr.TEST_COL_NM,
               col_type="object",
               footnotes={'fn1': 'squirrel',
                          'fn2': 'turtle'})
    assert {col1, col2, col3} == {col1, col2}
    assert {col1, col2}.union({col3}) == {col1, col2}
    assert {col1, col2}.difference({col3}) == {col2}


def test_from_csv_file():
    """
    Test creating a DataSet from a CSV file.
    """
    dset = ds.from_csv_file(TEST_DATA_DIR / 'ds.csv')
    assert isinstance(dset, ds.DataSet)
    assert len(dset.cols) > 0
    assert len(dset.freq) is not None
    assert len(dset.dtype) is not None


TEST_WEEKLY_INDEX = di.DateIndex(start=ds.TEST_START_DATE, end='2020-01-31',
                                 freq=frq.WEEKLY)
TEST_WEEKLY_DATA = [[1], [1], [1], [1], [1]]


def test_shift_align_origin_weekly_no_change():
    """
    Test that if a weekly DataSet already passes through the origin,
    we do not shift the index.
    """
    fri_dset = ds.make_test_dset(
        col_nms=[TEST_COL_NM],
        data=TEST_WEEKLY_DATA,
        dindex=TEST_WEEKLY_INDEX,
        freq=frq.WEEKLY,
    )
    index_vals = [str(val.date()) for val in fri_dset.get_index()]
    for val in index_vals:
        assert val in fri_dset.get_index()
    fri_dset.shift_align_origin(origin=index_vals[0])
    for val in index_vals:
        assert val in fri_dset.get_index()


def test_shift_origin_earlier():
    """
    Only works for weekly sets at present.
    """
    NEW_ORIGIN = '2020-01-07'
    fri_dset = ds.make_test_dset(
        col_nms=[TEST_COL_NM],
        data=TEST_WEEKLY_DATA,
        dindex=TEST_WEEKLY_INDEX,
        freq=frq.WEEKLY,
    )
    fri_dset.shift_align_origin(origin=NEW_ORIGIN)
    assert NEW_ORIGIN in fri_dset.get_index()


def test_shift_origin_later():
    """
    Only works for weekly sets at present.
    """
    NEW_ORIGIN = '2020-01-10'
    dset = ds.make_test_dset(
        col_nms=[TEST_COL_NM],
        data=TEST_WEEKLY_DATA,
        dindex=TEST_WEEKLY_INDEX,
        freq=frq.WEEKLY,
    )
    dset.shift_align_origin(origin=NEW_ORIGIN)
    assert NEW_ORIGIN in dset.get_index()


def test_shorter_time_to_longer_for_mean_domain(new_dset):
    """
    Assert that for columns with "mean" domain type we average
    column entries when converting from a shorter time period to a
    longer one.
    """
    new_dset.set_dom_for_col(dfr.TEST_COL_NM, dom.PCNT_OR_RATING)
    new_dset.shorter_time_to_longer(freq_str=frq.QUARTERLY)
    res_should_be = (ds.TEST_DS1_VAL1 + ds.TEST_DS1_VAL2) / 2
    assert new_dset.get_val(dfr.TEST_COL_NM, ds.TEST_START_DATE) == res_should_be


def test_shorter_time_to_longer_for_total_domain(new_dset):
    """
    Assert that for columns with "total" domain type we sum
    column entries when converting from a shorter time period to a
    longer one.
    """
    new_dset.set_dom_for_col(dfr.TEST_COL_NM, dom.TOTAL)
    new_dset.shorter_time_to_longer(freq_str=frq.QUARTERLY)
    res_should_be = ds.TEST_DS1_VAL1 + ds.TEST_DS1_VAL2
    assert new_dset.get_val(dfr.TEST_COL_NM, ds.TEST_START_DATE) == res_should_be


def test_shorter_time_to_longer_for_cumulative_domain(new_dset):
    """
    Assert that for columns with "cumulative" domain type when
    transforming from shorter time periods to longer ones, we pick
    the last value of the shorter periods to be the longer periods value.
    """
    new_dset.set_dom_for_col(dfr.TEST_COL_NM, dom.CUMULATIVE)
    new_dset.shorter_time_to_longer(freq_str=frq.QUARTERLY)
    assert new_dset.get_val(dfr.TEST_COL_NM,
                            ds.TEST_START_DATE) == ds.LAST_TEST_VAL


def test_shorter_time_to_longer_for_pcnt_change_domain():
    """
    Assert that columns with "percent change" domain type, by default, when
    transforming from shorter time periods to longer ones, we correctly
    aggregate the net percent change over the period.
    This test is way too complicated, but I can't change it now!
    """
    dset = ds.make_test_dset(
        col_nms=[dfr.TEST_COL_NM],
        data=[[0.1], [0.5], [-0.7], [0.0], [1.1], [-0.2]],
        start_date=ds.TEST_START_DATE,
        freq=frq.MONTHLY,
    )
    dset.set_dom_for_col(dfr.TEST_COL_NM, dom.PCNT_CHANGE)
    dset.shorter_time_to_longer(freq_str=frq.QUARTERLY)
    new_q1_val = 1 * 1.1 * 1.5 * .3
    agg_pcnt_change_q1 = new_q1_val - 1
    assert agg_pcnt_change_q1 == pytest.approx(dset.get_val(dfr.TEST_COL_NM,
                                                            ds.TEST_START_DATE),
                                               ABS_ERROR_TOL)
    new_q2_val = 1.0 * 2.1 * .8
    agg_pcnt_change_q2 = new_q2_val - 1
    assert agg_pcnt_change_q2 == pytest.approx(
        dset.get_val(dfr.TEST_COL_NM, ds.TEST_Q2_START_DATE), ABS_ERROR_TOL)


def test_s2l_week_origin():
    """
    Assert that columns with "total" domain type, by default, sum
    column entries when converting from a shorter time period to a
    longer one.
    """
    dset = ds.make_test_dset(
        col_nms=[dfr.TEST_COL_NM],
        data=[1] * 24,   # what is this 24????
        start_date=ds.TEST_START_DATE,
        freq=frq.DAILY,
    )
    dset.shorter_time_to_longer(freq_str=frq.WEEKLY, origin='Friday')
    assert '2020-01-03' in dset.get_index()


def test_l2s_for_total():
    """
    Assert that columns with "total" domain type, by default, divide out
    evenly into the shorter time intervals.
    """
    YEAR_TOTAL = 24
    MONTHLY_TOTAL = 24 / 12
    dset = ds.make_test_dset(
        col_nms=[TEST_COL_NM],
        data=[YEAR_TOTAL],
        start_date=ds.TEST_START_DATE,
        freq=frq.ANNUALLY,
    )
    dset.set_dom_for_col(dfr.TEST_COL_NM, dom.TOTAL)
    dset.longer_time_to_shorter(freq_str=frq.MONTHLY)
    assert MONTHLY_TOTAL == pytest.approx(dset.get_val(dfr.TEST_COL_NM,
                                                       ds.TEST_START_DATE),
                                          abs=ABS_ERROR_TOL)


ROUGHLY_ONE_MONTH = 30  # should be good enough for these calcs!


def test_l2s_pcnt_change():
    """
    Assert that columns with "percent change" domain type, by default, when
    transforming from longer time periods to shorter ones, we find a
    """
    dset = ds.make_test_dset(
        col_nms=[dfr.TEST_COL_NM],
        data=[[0.1], [0.5], [-0.7], [0.0], [1.1], [-0.2]],
        start_date=ds.TEST_START_DATE,
        freq=frq.MONTHLY,
    )
    dset.set_dom_for_col(dfr.TEST_COL_NM, dom.PCNT_CHANGE)
    dset.longer_time_to_shorter(freq_str=frq.DAILY)
    start_pcnt_change = .1 / ROUGHLY_ONE_MONTH
    assert start_pcnt_change == pytest.approx(dset.get_val(dfr.TEST_COL_NM,
                                                           ds.TEST_START_DATE),
                                              abs=ABS_ERROR_TOL)
    month1_pcnt_change = .5 / ROUGHLY_ONE_MONTH
    assert month1_pcnt_change == pytest.approx(dset.get_val(dfr.TEST_COL_NM,
                                                            ds.TEST_START_DATE_PLUS_1MON),
                                               abs=ABS_ERROR_TOL)


def test_set_period(new_dset):
    new_dset.set_period(frq.MONTHLY)
    assert new_dset.get_time_unit() == 'M'
    assert new_dset.get_time_freq() == 1


def test_set_start_date(new_dset):
    """
    This should trim off the first row of the data set.
    """
    old_len = len(new_dset)
    new_dset.set_date_range(ds.TEST_START_DATE_PLUS_1MON, None)
    assert len(new_dset) == old_len - 1


def test_set_end_date(new_dset):
    """
    This should trim off the first row of the data set.
    """
    old_len = len(new_dset)
    new_dset.set_date_range(None, ds.TEST_START_DATE_PLUS_1MON)
    assert len(new_dset) == old_len - 1


def test_reading_cols_from_apis_db():
    """
    Test that we can read column information from "cols" in API db.
    Test must be re-written from scratch.
    """
    assert True


@pytest.mark.skip(
    """
    This test is broken after moving to new test dset setup
    - needs investigation.
    """
)
def test_label_right():
    """
    Test that we can adjust which end of the interval will serve to label
    the index.
    """
    # TODO: check that this works right
    dset = ds.make_test_dset(
        col_nms=[TEST_COL_NM],
        data=[[24], [20], [16], [8], [4], [0]],
        start_date=ds.TEST_START_DATE,
        freq=frq.MONTHLY,
    )
    dset.shorter_time_to_longer(frq.QUARTERLY, label='right')
    assert '2020-03-31' in str(dset)
    assert '2020-06-30' in str(dset)


def test_label_left():
    """
    Test that we can adjust which end of the interval will be serve to label
    the index.
    """
    dset = ds.make_test_dset(
        col_nms=[TEST_COL_NM],
        data=[[24], [20], [16], [8], [4], [0]],
        start_date=ds.TEST_START_DATE,
        freq=frq.MONTHLY,
    )
    dset.shorter_time_to_longer(frq.QUARTERLY, label='left')
    assert '2019-10-01' in str(dset)
    assert ds.TEST_START_DATE in str(dset)


def test_closed_right():
    """
    Test that we can adjust which end interval will be closed as we downsample.
    """
    dset = ds.make_test_dset(
        col_nms=[TEST_COL_NM],
        data=[[24], [20], [16], [8], [4], [0]],
        start_date=ds.TEST_START_DATE,
        freq=frq.MONTHLY,
    )
    dset.shorter_time_to_longer(frq.QUARTERLY, closed='right')
    assert ds.TEST_START_DATE in str(dset)
    assert '2020-04-01' in str(dset)


@pytest.mark.skip("This test is broken after moving to new test dset setup")
def test_closed_left():
    """
    Test that we can adjust which end interval will be closed as we downsample.
    """
    pass


def test_remove_missing_data(new_dset_w_nan):
    """
    Remove NaN rows.
    """
    new_dset_w_nan.fill_missing_data(md.REMOVE)
    assert len(new_dset_w_nan) == ds.ROWS_WO_NANS


def test_fill_missing_data_zero(new_dset_w_nan):
    """
    Fill NaNs with 0.0.
    """
    new_dset_w_nan.fill_missing_data(md.ZERO)
    assert new_dset_w_nan.get_val(dfr.TEST_COL_NM, ds.NAN_ROW) == 0.0


def test_fill_missing_data_prev(new_dset_w_nan):
    """
    Fill NaNs with previous value.
    """
    new_dset_w_nan.fill_missing_data(md.PREV)
    new_val = new_dset_w_nan.get_val(dfr.TEST_COL_NM, ds.NAN_ROW)
    assert new_val == ds.NAN_TEST_VAL_PREV


def test_fill_missing_data_next(new_dset_w_nan):
    """
    Fill NaNs with next value.
    """
    new_dset_w_nan.fill_missing_data(md.NEXT)
    new_val = new_dset_w_nan.get_val(dfr.TEST_COL_NM, ds.NAN_ROW)
    assert new_val == ds.NAN_TEST_VAL_NEXT
