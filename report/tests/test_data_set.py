# Copyright © 2020 API MixMaster LLC. All rights reserved.

"""
This file contains the tests for the DataSet class.
"""
import copy
from copy import deepcopy
import json
import pathlib
import os

import numpy as np
import pytest
from unittest.mock import patch

import data.domain as dom
import data.freq as frq
import datasource.dtype as dtyp
import datasource.date_index as di
import datasource.data_frame as dfr
import datasource.missing_data as md
import datasource.sort_order as sord
import datasource.data_source as dsrc
import report.data_set as ds

from datasource.col import Col
from report.data_set import DataSet

TEST_DATA_DIR = './tests/data'
API_INFO_FILE = 'test_api_info.json'
API_DATA_FILE = 'test_api_data.json'

ABS_ERROR_TOL = .01

TEST_COL_NM = ds.TEST_COL_NM

# It doesn't really matter what fields are here: we just send them
# whatever they may be!
TITLE = 'title'
TEST_QRY_STR = {TITLE: 'Just a sample'}


@pytest.fixture(scope='function')
def dsrc_info():
    with open(f'{TEST_DATA_DIR}/{API_INFO_FILE}', 'r') as fl:
        return json.load(fl)


@pytest.fixture(scope='function')
@patch('api_data.cat_query.exists', return_value=True)
def test_dsrc(cat_mock, dsrc_info):
    return dsrc.DataSource.from_json(dsrc_info)


@pytest.fixture(scope='function')
def new_qtrly_dset():
    return ds.make_test_dset(
        col_nms=[TEST_COL_NM],
        data=[3],
        start_date='2020-02-15',
        freq=frq.QUARTERLY,
    )


@pytest.fixture(scope='function')
def new_yearly_dset():
    return ds.make_test_dset(
        col_nms=[TEST_COL_NM],
        data=[24],
        start_date='2020-03-15',
        freq=frq.ANNUALLY,
    )


@pytest.fixture(scope='function')
def new_date_shift_dset():
    return ds.make_test_dset(
        col_nms=[TEST_COL_NM],
        data=[[24], [20], [16], [8], [4], [0]],
        start_date=ds.TEST_START_DATE,
        freq=frq.MONTHLY,
    )


@pytest.fixture(scope='function')
def new_dset_w_nan():
    return ds.test_dset_w_nan()


@pytest.fixture(scope='function')
def new_dset():
    """
    Does a deepcopy so one test doesn't f*(& up another one.
    """
    return deepcopy(ds.TEST_DS1)


new_dset2 = new_dset


@pytest.fixture(scope='function')
def new_dframe():
    """
    Does a deepcopy so one test doesn't f*(& up another one.
    """
    return deepcopy(dfr.TEST_DFR)


@pytest.fixture(scope='function')
def new_drop_dframe():
    """
    Does a deepcopy on a second dataframe
    """
    return deepcopy(dfr.TEST_DFR_DROP_COLS)


def test_get_source(dsrc_info):
    assert isinstance(ds._get_source(dsrc_info), str)


def test_get_descr(dsrc_info):
    assert isinstance(ds._get_descr(dsrc_info), str)


def test_get_units(dsrc_info):
    assert isinstance(ds._get_units(dsrc_info), str)


def test_set_qry_str(new_dset):
    new_dset.set_qry_str(TEST_QRY_STR)
    ds_json = new_dset.to_json()
    assert TITLE in ds_json[ds.PARAMS]


def test_str(new_dset):
    assert isinstance(str(new_dset), str)


def test_format_col(new_dset):
    """
    Test formatting a column.
    """
    new_dset.format_col(ds.TEST_COL_NM, '.1%')
    res_should_be = str(ds.TEST_DS1_VAL1 * 100) + '.0%'
    # pandas seems to shift our dates to the end of the month,
    # so we have to fetch the value using ds.TEST_START_DATE_EOM
    assert new_dset.get_val(ds.TEST_COL_NM, ds.TEST_START_DATE_EOM) == res_should_be


def test_get_col_names(new_dset):
    for col_nm in new_dset.get_col_names():
        assert col_nm in new_dset


def test_get_dset_name(new_dset):
    """
    Tests the DataSet get_name method.
    """
    assert new_dset.get_name() == ds.TEST_DS1_NM


def test_set_dset_name(new_dset):
    """
    Tests the DataSet set_name method.
    """
    NEW_TITLE = 'test'
    new_dset.set_name(NEW_TITLE)
    assert new_dset.get_name() == NEW_TITLE


def test_stats(new_dset):
    """
    The data set's stats should be a STATS_SEP delimited string.
    """
    new_dset.calc_stats()
    stats = new_dset.get_stats()
    assert isinstance(stats, str)
    assert ds.STATS_SEP in stats


def test_var(new_dset):
    """
    The data set's variance should be a STATS_SEP delimited string.
    But if there are no column names, STATS_SEP won't appear.
    """
    new_dset.calc_var()
    var = new_dset.get_var()
    assert isinstance(var, str)


def test_skew(new_dset):
    """
    The data set's skew should be a STATS_SEP delimited string.
    But if there are no column names, STATS_SEP won't appear.
    """
    new_dset.calc_skew()
    skew = new_dset.get_skew()
    assert isinstance(skew, str)


def test_kurt(new_dset):
    """
    The data set's kurt should be a STATS_SEP delimited string.
    But if there are no column names, STATS_SEP won't appear.
    """
    new_dset.calc_kurt()
    kurt = new_dset.get_kurt()
    assert isinstance(kurt, str)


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


def test_get_first_date(new_dset):
    assert new_dset.get_first_date() == ds.TEST_START_DATE_EOM


def test_get_last_date(new_dset):
    assert new_dset.get_last_date() == ds.TEST_DI_LAST_DATE


def test_is_date_in_index(new_dset):
    assert new_dset.is_date_in_index(ds.TEST_START_DATE_EOM)


def test_not_is_date_in_index(new_dset):
    """
    Test some random date surely not in the index.
    """
    assert not new_dset.is_date_in_index('1900/01/01')


def test_floor_month():
    dset = ds.make_test_dset(
        col_nms=[dfr.TEST_COL_NM],
        data=[24],
        start_date='2020-02-15',
        freq=frq.MONTHLY,
    )
    dset.floor()
    assert dset.is_date_in_index('2020-02-01')


def test_floor_year(new_yearly_dset):
    """
    See if we bring year to its `floor` properly.
    """
    new_yearly_dset.floor()
    assert new_yearly_dset.is_date_in_index(ds.TEST_START_DATE)


def test_floor_quarter(new_qtrly_dset):
    new_qtrly_dset.floor()
    assert new_qtrly_dset.is_date_in_index(ds.TEST_START_DATE)


def test_is_same_freq(new_yearly_dset):
    assert ds.is_same_freq([new_yearly_dset, new_yearly_dset])


def test_is_not_same_freq(new_qtrly_dset, new_yearly_dset):
    assert not ds.is_same_freq([new_qtrly_dset, new_yearly_dset])


def test_exists_index_overlap(new_dset, new_dset2):
    assert ds.exists_index_overlap([new_dset, new_dset2])


def test_exists_index_overlap(new_dset):
    """
    These data sets have no common dates, so we can't join 'em!
    """
    later_dset = ds.test_dset_plus3()
    assert not ds.exists_index_overlap([new_dset, later_dset])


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
                 descr='test ds that starts on jan 1st 2020')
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

@patch('api_data.cat_query.exists', return_value=True)
def test_drop_cols(mock_cat, new_drop_dframe):
    good_dsrc_copy = dsrc.GOOD_DSRC_JSON.copy()
    good_dsrc_copy[ds.DATA_COL] = ds.TEST_COL2_NM
    new_ds = dsrc.DataSource.from_json(good_dsrc_copy)
    ds.drop_cols(new_ds, new_drop_dframe)
    assert ds.COL_TO_DROP not in new_drop_dframe


def test_rename_cols(new_dframe):
    col = ds.get_single_col(ds.RENAME_TEST_DSRC_INFO, new_dframe)
    ds.rename_col(ds.RENAME_TEST_DSRC_INFO, new_dframe, col)
    assert ds.COL_NEW_NM in new_dframe


def test_gen_new_col_nms():
    """
    Test that the user can rename columns in the DataSet.
    Test must be re-written from scratch.
    """
    assert True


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
        our_hdrs=dict(hdr='val'),
        api_resp_hdrs=dict(resp_code='things went well!'),
        cols=[Col(name=dfr.TEST_COL_NM), Col(name='b')],
    )
    ds2 = ds1.copy()
    assert ds1 == ds2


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
    dset = ds.from_csv_file(f'{TEST_DATA_DIR}/ds.csv')
    assert isinstance(dset, ds.DataSet)
    assert len(dset.cols) > 0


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
    dset.longer_time_to_shorter(freq_str=frq.MONTHLY, rolling=False)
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
    dset.longer_time_to_shorter(freq_str=frq.DAILY, rolling=False)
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


@pytest.mark.skip('Investigating why this is broken.')
def test_label_right(new_date_shift_dset):
    """
    Test that we can adjust which end of the interval will serve to label
    the index.
    """
    new_date_shift_dset.shorter_time_to_longer(frq.QUARTERLY, label='right')
    assert new_date_shift_dset.is_date_in_index(ds.TEST_Q1_END_DATE)
    assert new_date_shift_dset.is_date_in_index(ds.TEST_Q2_END_DATE)


def test_label_left(new_date_shift_dset):
    """
    Test that we can adjust which end of the interval will be serve to label
    the index.
    """
    new_date_shift_dset.shorter_time_to_longer(frq.QUARTERLY, label='left')
    assert new_date_shift_dset.is_date_in_index(ds.TEST_START_DATE_MINUS_1Q)
    assert new_date_shift_dset.is_date_in_index(ds.TEST_START_DATE)


def test_closed_right(new_date_shift_dset):
    """
    Test that we can adjust which end interval will be closed as we downsample.
    """
    new_date_shift_dset.shorter_time_to_longer(frq.QUARTERLY, closed='right')
    assert new_date_shift_dset.is_date_in_index(ds.TEST_START_DATE)
    assert new_date_shift_dset.is_date_in_index(ds.TEST_Q2_START_DATE)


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


def test_str_to_num_int():
    assert isinstance(ds.str_to_num("34"), int)


def test_str_to_num_float():
    assert isinstance(ds.str_to_num("34.78"), float)


def test_str_to_num_not_numeric():
    assert ds.str_to_num("Not a number") is None


def test_fmt_val_for_json_nan():
    assert ds.fmt_val_for_json(np.NAN) is None


def test_fmt_val_for_json_int64():
    ret = ds.fmt_val_for_json(np.int64(1729))
    assert isinstance(ret, int)


def test_fmt_val_for_json_float64():
    ret = ds.fmt_val_for_json(np.float64(3.142998923849))
    assert isinstance(ret, float)


def test_dset_from_raw_data(dsrc_info, test_dsrc):
    API_ID = 'FakeAPI'
    with open(f'{TEST_DATA_DIR}/{API_DATA_FILE}', 'r') as fl:
        data_json = json.load(fl)
    assert isinstance(ds.dset_from_raw_data(API_ID, dsrc_info, data_json,
                                            test_dsrc),
                      ds.DataSet)


def test_prep_for_delivery(new_dset):
    new_dset.prep_for_delivery()
    assert new_dset.stats is not None
    assert new_dset.corrs is not None
    assert new_dset.var is not None
    assert new_dset.skew is not None
    assert new_dset.kurt is not None


def test_to_csv(new_dset):
    assert isinstance(new_dset.to_csv(), str)


def test_rename_col(new_dset):
    new_dset.rename_col(TEST_COL_NM, 'A new name')
    assert new_dset.get_col_by_nm('A new name') is not None


def test_rename_col_bad_name(new_dset):
    with pytest.raises(IndexError):
        new_dset.rename_col('Not a col name', 'A new name')


def test_adj_freq_longer(new_dset):
    new_dset.adj_freq(frq.QUARTERLY)
    assert new_dset.get_freq() == frq.QUARTERLY


def test_adj_freq_shorter(new_dset):
    new_dset.adj_freq(frq.DAILY)
    assert new_dset.get_freq() == frq.DAILY


def test_concat(new_dset, new_dset2):
    assert isinstance(ds.concat([new_dset, new_dset2]), ds.DataSet)
