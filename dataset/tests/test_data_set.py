# Copyright © 2020 API MixMaster LLC. All rights reserved.

"""
This file contains the tests for the DataSet class.
"""
import copy
import os
from copy import deepcopy
from unittest.mock import patch
import pandas as pd
import pathlib
import pytest

import dataset.time_fmts as tfmt
import dataset.constants as dsc
import dataset.primary_key as pk
import dataset.stype as styp
import dataset.data_set as ds

from dataset.data_set import (
    DataSet, Col, DATA_DESCR, DEF_ORDER, DROP_COLS,
    RENAME_COLS, DEF_DATA_DESCR
)
from dataset.data_set import ADD_COLS
from dataset.response_parser import (
    DATA_PATH, DATA_KIND, COL_HDR_PATH,
    COL_HDR_KIND, VALUE, KEY
)
from dataset.tests.utils import custom_resp

TEST_DATA_DIR = pathlib.Path(os.getenv('TEST_DATA_DIR', '../test_data'))
NON_EXISTENT_API = "-1"

COL1 = "col1"
COL2 = "col2"

ABS_ERROR_TOL = .001


@pytest.mark.skip("Feature under development.")
def test_dsers_contains():
    """
    Test the DataSeries' __contains__ special method.
    """
    dsers = ds.get_test_dsers(ds.TEST_DSERS)
    assert '2020-01-01' in dsers
    assert '1999-01-01' not in dsers


def test_restrict_beg():
    """
    Tests that we can restrict the domain of a DataSeries.
    """
    dsers = ds.get_test_dsers(ds.TEST_DSERS)
    dsers.restrict(beg='2020-02-01')
    assert '2020-01-01' not in str(dsers.series.index)
    assert '2020-02-01' in str(dsers.series.index)


def test_restrict_end():
    """
    Tests that we can restrict the domain of a DataSeries.
    """
    dsers = ds.get_test_dsers(ds.TEST_DSERS)
    dsers.restrict(end='2020-02-01')
    assert '2020-03-01' not in str(dsers.series.index)
    assert '2020-02-01' in str(dsers.series.index)


def test_get_last_date():
    dset = ds.get_test_dset(ds.TEST_DS1)
    assert dset.get_last_date() == '2020-02-29'


def test_pk_by_col_nm():
    assert isinstance(pk.pk_by_col_nm(ds.TEST_COL_NM, ds.TEST_DF1),
                      pd.DataFrame)


def test_get_common_pk_nm():
    """
    WEEK needs a number before it to be a valid stype.
    """
    assert isinstance(pk.get_common_pk_nm(dsc.TIME_SERIES, f"1{tfmt.WEEK}"), str)


def test_floor_month():
    ds.TEST_DS_1MON._floor()
    assert '2020-02-01' in str(ds.TEST_DS_1MON)


def test_floor_year():
    """
    See if we bring year to its `floor` properly.
    """
    dset = copy.deepcopy(ds.TEST_DS_1YR)
    dset._floor()
    assert '2020-01-01' in str(dset)


def test_floor_quarter():
    dset = copy.deepcopy(ds.TEST_DS_QUARTER)
    dset._floor()
    assert '2020-01-01' in str(dset)


def test_col_str():
    footnotes = {DATA_DESCR: DEF_DATA_DESCR}
    col = Col(name=ds.TEST_COL_NM, type_='float64', footnotes=footnotes)
    col_str = str(col)

    assert ds.TEST_COL_NM in col_str
    assert 'float64' in col_str
    assert DATA_DESCR in col_str
    assert DEF_DATA_DESCR in col_str
    assert ds.DOMAIN_TYPE in col_str


def test_ds_str():
    """
    Test must be rewritten from scratch.
    """
    assert True


def test_to_json():
    """
    Testing whether to_json() really creates a dictionary.
    """
    dset = DataSet(name="hello world", descr="I'm here for my test.")
    assert type(dset.to_json()) is dict


def test_repr():
    """
    Make sure `__repr__()` returns a dictionary with NAME as a key.
    """
    dset = DataSet(name="hello world", descr="I'm here for my test.")
    assert ds.NAME in repr(dset)


def test_len_no_data():
    """
    Testing whether DataSet's len works when it has no data at all.
    """
    dset = DataSet(name="hello world", descr="I'm here for my test.")
    assert len(dset) == 0


def test_len_w_data():
    """
    Test len method works when the DataSet has data.
    """
    common_pk_nm = pk.get_common_pk_nm(dsc.TIME_SERIES, styp.DAILY)

    index = pd.date_range(start='1/1/2020',
                          periods=3,
                          freq=styp.DAILY,
                          name=common_pk_nm)
    data = [1, 2, 3]
    col_nms = ['val_1']

    df1 = pd.DataFrame(data=data,
                       index=index,
                       columns=col_nms)

    ds1 = DataSet(name='test',
                  descr='test ds that starts on jan 1st 2020',
                  dtype=dsc.TIME_SERIES,
                  stype=styp.DAILY,
                  df=df1)

    assert len(ds1) == len(data)


def test_from_json_retains_types():
    """
    Test that we correctly retain each column's datatype when constructing
    a dataset from json.
    Test must be rewritten from scratch.
    """
    assert True


def test_eq():
    """
    Test DataSet __eq__ method.
    """
    assert ds.TEST_DS1 == deepcopy(ds.TEST_DS1)


def test_not_eq():
    """
    Test DataSet __eq__ method where two DS don't ==.
    """
    assert ds.TEST_DS1 != ds.TEST_DS2


@patch('dataset.data_set.call')
def test_user_supplied_column(call):
    """
    Test that the user can insert a column with a single, repeated entry.
    """
    api = {
        ADD_COLS: {
            "metal": "gold"
        },
        ds.DTYPE: dsc.TIME_SERIES,
        ds.STYPE: '1MS',
        COL_HDR_PATH: ['observations'],
        COL_HDR_KIND: KEY,
        DATA_PATH: ['observations'],
        DATA_KIND: VALUE,
    }
    resp = custom_resp(
        json_resp={"observations": [
            {"date": "2020-01-01",
             COL1: 1,
             COL2: 2
             },
            {"date": "2020-02-01",
             COL1: 3,
             COL2: 4
             }
        ]
        })

    call.return_value = api, resp

    dset = ds.from_api_call(NON_EXISTENT_API)

    assert set(dset.data.columns) == {"metal", COL1, COL2}


@patch('dataset.data_set.call')
def test_weekly_json(call):
    """
    Test getting a quarterly time series json response.
    """
    api = {
        ds.DTYPE: dsc.TIME_SERIES,
        ds.STYPE: f'1{tfmt.WEEK}',
        COL_HDR_PATH: ['observations'],
        COL_HDR_KIND: KEY,
        DATA_PATH: ['observations'],
        DATA_KIND: VALUE,
    }
    resp = custom_resp(
        json_resp=
        {"observations": [
            {"date": "2021-01-03",
             COL1: 1,
             COL2: 2
             },
            {"date": "2021-01-10",
             COL1: 3,
             COL2: 4
             }
        ]}
    )

    call.return_value = api, resp

    ds_json = ds.from_api_call(NON_EXISTENT_API).to_json()

    assert ds_json[ds.DATA] == {
        '2021-01-03': {COL1: 1, COL2: 2},
        '2021-01-10': {COL1: 3, COL2: 4},
    }


@patch('dataset.data_set.call')
def test_quarterly_json(call):
    """
    Test getting a quarterly time series json response.
    """
    api = {
        ds.DTYPE: dsc.TIME_SERIES,
        ds.STYPE: f'1{tfmt.QUARTER}',
        COL_HDR_PATH: ['observations'],
        COL_HDR_KIND: KEY,
        DATA_PATH: ['observations'],
        DATA_KIND: VALUE,
    }
    resp = custom_resp(
        json_resp={"observations": [
            {"date": "2020-01-01",
             COL1: 1,
             COL2: 2
             },
            {"date": "2020-04-01",
             COL1: 3,
             COL2: 4
             }
        ]
        })

    call.return_value = api, resp

    ds_json = ds.from_api_call(NON_EXISTENT_API).to_json()

    assert ds_json[ds.DATA] == {
        '2020-01': {COL1: 1, COL2: 2},
        '2020-04': {COL1: 3, COL2: 4},
    }


@patch('dataset.data_set.call')
def test_drop_cols(call):
    """
    Test that the user can insert a column with a single, repeated entry.
    """
    api = {
        DROP_COLS: ['realtime_start', 'realtime_end', 'not-a-col-in-the-data'],
        ds.DTYPE: dsc.TIME_SERIES,
        ds.STYPE: '1MS',
        COL_HDR_PATH: ['observations'],
        COL_HDR_KIND: KEY,
        DATA_PATH: ['observations'],
        DATA_KIND: VALUE,
    }
    resp = custom_resp(
        json_resp={"observations": [
            {"date": "2020-01-01",
             COL1: 1,
             COL2: 2,
             "realtime_start": "2021-12-12",
             "realtime_end": "2021-12-12",
             },
            {"date": "2020-02-01",
             COL1: 3,
             COL2: 4,
             "realtime_start": "2021-12-12",
             "realtime_end": "2021-12-12",
             }
        ]
        })

    call.return_value = api, resp

    dset = ds.from_api_call(NON_EXISTENT_API)

    assert set(dset.data.columns) == {COL1, COL2}


@patch('dataset.data_set.call')
def test_rename_cols(call):
    """
    Test that the user can rename columns in the API DB.
    """
    api = {
        RENAME_COLS: {
            COL1: 'new name 1',
            COL2: 'new name 2'
        },
        ds.DTYPE: dsc.TIME_SERIES,
        ds.STYPE: styp.MONTHLY,
        COL_HDR_PATH: ['observations'],
        COL_HDR_KIND: KEY,
        DATA_PATH: ['observations'],
        DATA_KIND: VALUE,
    }
    resp = custom_resp(
        json_resp={"observations": [
            {"date": "2020-01-01",
             COL1: 1,
             COL2: 2,
             },
            {"date": "2020-02-01",
             COL1: 3,
             COL2: 4,
             }
        ]
        })

    call.return_value = api, resp

    dset = ds.from_api_call(NON_EXISTENT_API)

    assert set(dset.data.columns) == {"new name 1", "new name 2"}


def test_data_set_copy():
    """
    Test that we can deep copy DataSets.
    """
    ds1 = DataSet(
        name='test',
        descr='test descr',
        tag='tag',
        dtype=dsc.TIME_SERIES,
        stype=styp.DAILY,
        our_hdrs=dict(hdr='val'),
        api_resp_hdrs=dict(resp_code='things went well!'),
        cols=[Col(name=ds.TEST_COL_NM), Col(name='b')],
        df=ds.TEST_DF1
    )
    ds2 = ds1.copy()

    assert ds1 == ds2
    assert id(ds1) != id(ds2)
    assert id(ds1.data) != id(ds2.data)
    for ds1_col in ds1.cols:
        ds2_col = ds2.get_col(ds1_col.name)
        assert id(ds1_col) != id(ds2_col)


def test_col_set():
    """
    Tests that sets of Columns behave in the expected manner.
    """
    col1 = Col(name=ds.TEST_COL_NM,
               type_="object",
               footnotes={'fn1': 'squirrel',
                          'fn2': 'turtle'})
    col2 = Col(name='b',
               type_="int64",
               footnotes={'fn1': 'squirrel',
                          'fn2': 'turtle'})
    col3 = Col(name=ds.TEST_COL_NM,
               type_="object",
               footnotes={'fn1': 'squirrel',
                          'fn2': 'turtle'})
    assert {col1, col2, col3} == {col1, col2}
    assert {col1, col2}.union({col3}) == {col1, col2}
    assert {col1, col2}.difference({col3}) == {col2}


def test_def_sort_order():
    """
    Test that a DataSet's default sort order.
    """
    dset = DataSet(name='test',
                   descr='test')
    assert dset.order == DEF_ORDER


def test_from_csv_file():
    """
    Test creating a DataSet from a CSV file.
    """
    dset = ds.from_csv_file(TEST_DATA_DIR / 'ds.csv')
    assert isinstance(dset, ds.DataSet)
    assert len(dset.cols) > 0
    assert len(dset.stype) is not None
    assert len(dset.dtype) is not None


def test_shift_align_origin_weekly_no_change():
    """
    Test that if a weekly DataSet already passes through the origin,
    we do not shift the index.
    """
    dset = ds.get_test_dset(ds.TEST_DS_1W_FRI)
    index_vals = [str(val.date()) for val in dset.data.index]
    for val in index_vals:
        assert val in dset.data.index
    dset.shift_align_origin(origin=index_vals[0])
    for val in index_vals:
        assert val in dset.data.index


def test_shift_align_origin_weekly_backward():
    """
    Test shifting a Friday DataSet to occur on Tuesdays. Should shift backward,
    as Friday is closer to the previous Tuesday than next Tuesday.
    """
    dset = ds.get_test_dset(ds.TEST_DS_1W_FRI)
    assert '2020-01-07' not in dset.data.index
    dset.shift_align_origin(origin='2020-01-07')
    assert '2020-01-07' in dset.data.index


def test_shift_align_origin_weekly_forward():
    """
    Test shifting a Tuesday DataSet to occur on Fridays. Should shift forward,
    as Tuesday is closer to the next Friday than the previous Friday.
    """
    dset = ds.get_test_dset(ds.TEST_DS_1W_TUES)
    assert '2020-01-10' not in dset.data.index
    dset.shift_align_origin(origin='2020-01-10')
    assert '2020-01-10' in dset.data.index


def test_shorter_time_to_longer_for_total():
    """
    Assert that columns with "total" domain type, by default, sum
    column entries when converting from a shorter time period to a
    longer one.
    """
    dset = copy.deepcopy(ds.TEST_DS1)
    dset.get_col(ds.TEST_COL_NM).domain_type = ds.TOTAL
    dset.shorter_time_to_longer(styp_str=styp.ANNUALLY)
    assert dset.data[ds.TEST_COL_NM]['2020-01-01'] == 3


def test_s2l_cumulative():
    """
    Assert that columns with "cumulative" domain type, by default, when
    transforming from shorter time periods to longer ones, we pick
    the last shorter period's value to represent the longer periods value.
    """
    dset = copy.deepcopy(ds.TEST_DS1)
    dset.get_col(ds.TEST_COL_NM).domain_type = ds.CUMULATIVE
    dset.shorter_time_to_longer(styp_str=styp.ANNUALLY)
    assert dset.data[ds.TEST_COL_NM]['2020-01-01'] == 2


def test_s2l_pcnt_change():
    """
    Assert that columns with "percent change" domain type, by default, when
    transforming from shorter time periods to longer ones, we correctly
    aggregate the net percent change over the period.
    """
    dset = copy.deepcopy(ds.TEST_DS_PCNT_CHANGE)
    dset.get_col(ds.TEST_COL_NM).domain_type = ds.PCNT_CHANGE
    dset.shorter_time_to_longer(styp_str=styp.QUARTERLY)
    assert 0.495 == pytest.approx(dset.data[ds.TEST_COL_NM]['2020-01-01'],
                                  ABS_ERROR_TOL)
    assert 1.680 == pytest.approx(
        dset.data[ds.TEST_COL_NM]['2020-04-01'], ABS_ERROR_TOL
    )


def test_s2l_week_origin():
    """
    Assert that columns with "total" domain type, by default, sum
    column entries when converting from a shorter time period to a
    longer one.
    """
    dset = copy.deepcopy(ds.TEST_DS_DAILY)
    dset.shorter_time_to_longer(styp_str=styp.WEEKLY, origin='Friday')
    assert '2020-01-03' in dset.data.index


def test_l2s_for_total():
    """
    Assert that columns with "total" domain type, by default, divide out
    evenly into the shorter time intervals.
    """
    dset = copy.deepcopy(ds.TEST_DS_1YR)
    dset.get_col(ds.TEST_COL_NM).domain_type = ds.TOTAL
    dset.longer_time_to_shorter(stype_str=styp.MONTHLY)
    assert 2 == pytest.approx(dset.data[ds.TEST_COL_NM]['2020-01-01'],
                              ABS_ERROR_TOL)
    assert 2 == pytest.approx(dset.data[ds.TEST_COL_NM]['2020-12-01'],
                              ABS_ERROR_TOL)


def test_l2s_cumulative():
    """
    Assert that columns with "cumulative" domain type, by default, when
    transforming from longer time periods to shorter ones, we linearly
    interpolate.
    """
    dset = copy.deepcopy(ds.TEST_DS_1YR)
    dset.get_col(ds.TEST_COL_NM).domain_type = ds.CUMULATIVE
    dset.longer_time_to_shorter(stype_str=styp.MONTHLY)
    assert dset.data[ds.TEST_COL_NM]['2020-01-01'] == 0
    assert dset.data[ds.TEST_COL_NM]['2020-12-01'] == 24


def test_l2s_pcnt_change():
    """
    Assert that columns with "percent change" domain type, by default, when
    transforming from longer time periods to shorter ones, we find a
    """
    dset = copy.deepcopy(ds.TEST_DS_PCNT_CHANGE)
    dset.get_col(ds.TEST_COL_NM).domain_type = ds.PCNT_CHANGE
    dset.longer_time_to_shorter(stype_str=styp.DAILY)
    assert 0.003 == pytest.approx(dset.data[ds.TEST_COL_NM]['2020-01-01'],
                                  abs=ABS_ERROR_TOL)
    assert 0.016 == pytest.approx(dset.data[ds.TEST_COL_NM]['2020-02-01'],
                                  abs=ABS_ERROR_TOL)


def test_l2s_cumulative_2():
    """
    Assert that columns with "cumulative" domain type, by default, when
    transforming from longer time periods to shorter ones, we linearly
    interpolate.

    When there's more than one data point in the original dataset,
    extrapolate a value for the first data point of the result dataset.
    """
    dset = copy.deepcopy(ds.TEST_DS_2YR)
    dset.get_col(ds.TEST_COL_NM).domain_type = ds.CUMULATIVE
    dset.longer_time_to_shorter(stype_str=styp.MONTHLY)
    assert dset.data[ds.TEST_COL_NM]['2020-01-01'] == 12
    assert dset.data[ds.TEST_COL_NM]['2020-12-01'] == 24
    assert dset.data[ds.TEST_COL_NM]['2021-12-01'] == 36


@pytest.mark.skip("Test fails when it is December.")
def test_l2s_for_total_current_year():
    """
    Assert that we can l2s a dataset with a "total" column.
    """
    dset = copy.deepcopy(ds.TEST_DS_CURRENT_YR)
    dset.get_col(ds.TEST_COL_NM).domain_type = ds.TOTAL
    dset.longer_time_to_shorter(stype_str=styp.MONTHLY)
    today = tfmt.now().today()
    assert f'{today.year}-{today.month}-01' in dset.data.index
    assert f'{today.year}-{today.month + 1}-01' not in dset.data.index


def test_set_period():
    dset = copy.deepcopy(ds.TEST_DS1)
    dset.set_period(styp.MONTHLY)
    assert dset.get_time_unit() == 'M'
    assert dset.get_time_freq() == 1


@patch('dataset.data_set.call')
def test_reading_cols_from_apis_db(call):
    """
    Test that we can read column information from "cols" in API db.
    """
    new_col_nm = 'new_column'
    api = {
        ds.API_COLS: {
            ds.TEST_COL_NM: {
                ds.API_RENAME: new_col_nm,
                ds.DOMAIN_TYPE: ds.TOTAL
            },
            ds.TEST_COL2_NM: {
                ds.DROP: True
            }
        },
        ds.DTYPE: dsc.TIME_SERIES,
        ds.STYPE: styp.MONTHLY,
        COL_HDR_PATH: ['observations'],
        COL_HDR_KIND: KEY,
        DATA_PATH: ['observations'],
        DATA_KIND: VALUE,
    }
    resp = custom_resp(json_resp=ds.TEST_RESP_JSON)
    call.return_value = api, resp
    dset = ds.from_api_call(NON_EXISTENT_API)
    assert dset.get_col(new_col_nm)
    assert dset.get_col(new_col_nm).domain_type == ds.TOTAL
    assert not dset.get_col(ds.TEST_COL2_NM)


def test_to_sorted_json():
    dset = ds.get_test_dset(ds.TEST_DS1)
    ds_json = dset.to_sorted_json()
    assert isinstance(ds_json[ds.COLS], list)
    assert isinstance(ds_json[ds.DATA], list)
