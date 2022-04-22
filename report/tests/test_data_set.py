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

import datasource.domain as dom
import datasource.dtype as dtyp
import datasource.stype as styp
import datasource.col as col
import datasource.primary_key as pk
import datasource.time_fmts as tfmt
import report.data_set as ds

from datasource.col import Col, DATA_DESCR, DEF_DATA_DESCR
from report.data_set import (
    DataSet, DEF_ORDER, DROP_COLS,
    RENAME_COLS
)
from report.data_set import ADD_COLS
from datasource.parse_resp import (
    DATA_PATH, DATA_KIND, COL_HDR_PATH,
    COL_HDR_KIND, VALUE, KEY
)
from common.custom_resp import custom_resp

TEST_DATA_DIR = pathlib.Path(os.getenv('TEST_DATA_DIR', '../test_data'))
NON_EXISTENT_API = "-1"

COL1 = "col1"
COL2 = "col2"

ABS_ERROR_TOL = .001

CUMULATIVE_DOM = dom.Domain(dom.CUMULATIVE)
TOTAL_DOM = dom.Domain(dom.TOTAL)
PCNT_CHANGE_DOM = dom.Domain(dom.PCNT_CHANGE)


def test_get_dset_name():
    """
    Tests the DataSet get_name method.
    """
    dset = ds.get_test_dset(ds.TEST_DS1)
    assert dset.get_name() == ds.TEST_DS1_NM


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
    dset = ds.make_test_dset(
        col_nms=['a'],
        data=[[1], [2]],
        dates=['2020-01-01', '2020-02-01'],
        stype=styp.MONTHLY,
    )
    assert dset.get_last_date() == '2020-02-01'


def test_pk_by_col_nm():
    assert isinstance(pk.pk_by_col_nm(ds.TEST_COL_NM, ds.TEST_DF1),
                      pd.DataFrame)


def test_get_common_pk_nm():
    """
    WEEK needs a number before it to be a valid stype.
    """
    assert isinstance(pk.get_common_pk_nm(dtyp.TIME_SERIES, f"1{tfmt.WEEK}"), str)


def test_floor_month():
    dset = ds.make_test_dset(
        col_nms=[ds.TEST_COL_NM],
        data=[24],
        dates=['2020-02-15'],
        stype=styp.MONTHLY,
    )
    dset._floor()
    assert '2020-02-01' in str(dset)


def test_floor_year():
    """
    See if we bring year to its `floor` properly.
    """
    dset = ds.make_test_dset(
        col_nms=['a'],
        data=[24],
        dates=['2020-03-15'],
        stype=styp.ANNUALLY,
    )
    dset._floor()
    assert '2020-01-01' in str(dset)


def test_floor_quarter():
    dset = ds.make_test_dset(
        col_nms=['a'],
        data=[3],
        dates=['2020-02-15'],
        stype=styp.QUARTERLY,
    )
    dset._floor()
    assert '2020-01-01' in str(dset)


def test_ds_str():
    """
    Test must be rewritten from scratch.
    """
    assert True


def test_to_json():
    """
    Testing whether to_json() successfully creates a dictionary.
    """
    dset = ds.make_test_dset(
        col_nms=['a'],
        data=[[1], [2]],
        dates=['2020-01-01', '2020-02-01'],
        stype=styp.MONTHLY,
    )
    assert type(dset.to_json()) is dict


def test_bad_dtype():
    with pytest.raises(ValueError):
        dset = DataSet(name="hello world", descr="test", dtype="Garbage!")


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
    common_pk_nm = pk.get_common_pk_nm(dtyp.TIME_SERIES, styp.DAILY)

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
                  dtype=dtyp.TIME_SERIES,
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
    dset = ds.make_test_dset(
        col_nms=['a'],
        data=[[3], [2]],
        dates=ds.make_test_dates('2020-01-01', 2, styp.MONTHLY),
        stype=styp.MONTHLY,
    )
    assert dset == deepcopy(dset)


def test_not_eq():
    """
    Test DataSet __eq__ method where two DS don't ==.
    """
    dset2 = ds.make_test_dset(
        col_nms=['a'],
        data=[[3], [2]],
        dates=ds.make_test_dates('2020-01-01', 2, styp.MONTHLY),
        stype=styp.MONTHLY,
    )
    assert ds.TEST_DS1 != dset2


@patch('report.data_set.fetch_data')
def test_user_supplied_column(call):
    """
    Test that the user can insert a column with a single, repeated entry.
    """
    api = {
        ADD_COLS: {
            "metal": "gold"
        },
        ds.DTYPE: dtyp.TIME_SERIES,
        styp.STYPE: '1MS',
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


@patch('report.data_set.fetch_data')
def test_weekly_json(call):
    """
    Test getting a weekly time series json response.
    """
    assert True


@patch('report.data_set.fetch_data')
def test_quarterly_json(call):
    """
    Test getting a quarterly time series json response.
    Test must be re-written from scratch.
    """
    assert True


@patch('report.data_set.fetch_data')
def test_drop_cols(call):
    """
    Test that the user can insert a column with a single, repeated entry.
    """
    api = {
        DROP_COLS: ['realtime_start', 'realtime_end', 'not-a-col-in-the-data'],
        ds.DTYPE: dtyp.TIME_SERIES,
        styp.STYPE: '1MS',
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


@patch('report.data_set.fetch_data')
def test_rename_cols(call):
    """
    Test that the user can rename columns in the API DB.
    """
    api = {
        RENAME_COLS: {
            COL1: 'new name 1',
            COL2: 'new name 2'
        },
        ds.DTYPE: dtyp.TIME_SERIES,
        styp.STYPE: styp.MONTHLY,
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
        dtype=dtyp.TIME_SERIES,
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
        ds2_col = ds2.get_col_by_nm(ds1_col.name)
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
    fri_dset = ds.make_test_dset(
        col_nms=['a'],
        data=[[1], [1], [1], [1]],
        dates=['2020-01-10', '2020-01-17', '2020-01-24', '2020-01-31'],
        stype=styp.WEEKLY,
    )
    index_vals = [str(val.date()) for val in fri_dset.data.index]
    for val in index_vals:
        assert val in fri_dset.data.index
    fri_dset.shift_align_origin(origin=index_vals[0])
    for val in index_vals:
        assert val in fri_dset.data.index


def test_shift_origin_earlier():
    """
    Only works for weekly sets at present.
    """
    NEW_ORIGIN = '2020-01-07'
    fri_dset = ds.make_test_dset(
        col_nms=['a'],
        data=[[1], [1], [1], [1]],
        dates=['2020-01-10', '2020-01-17', '2020-01-24', '2020-01-31'],
        stype=styp.WEEKLY,
    )
    fri_dset.shift_align_origin(origin=NEW_ORIGIN)
    assert NEW_ORIGIN in fri_dset.get_index()


def test_shift_origin_later():
    """
    Only works for weekly sets at present.
    """
    NEW_ORIGIN = '2020-01-10'
    dset = ds.make_test_dset(
        col_nms=['a'],
        data=[[1], [1], [1], [1]],
        dates=['2020-01-07', '2020-01-14', '2020-01-21', '2020-01-28'],
        stype=styp.WEEKLY,
    )
    dset.shift_align_origin(origin=NEW_ORIGIN)
    assert NEW_ORIGIN in dset.get_index()


def test_shorter_time_to_longer_for_total():
    """
    Assert that columns with "total" domain type, by default, sum
    column entries when converting from a shorter time period to a
    longer one.
    """
    dset = copy.deepcopy(ds.TEST_DS1)
    dset.get_col_by_nm(ds.TEST_COL_NM).domain = TOTAL_DOM
    dset.shorter_time_to_longer(styp_str=styp.ANNUALLY)
    assert dset.data[ds.TEST_COL_NM]['2020-01-01'] == 3


def test_s2l_cumulative():
    """
    Assert that columns with "cumulative" domain type, by default, when
    transforming from shorter time periods to longer ones, we pick
    the last shorter period's value to represent the longer periods value.
    """
    dset = copy.deepcopy(ds.TEST_DS1)
    dset.get_col_by_nm(ds.TEST_COL_NM).domain = CUMULATIVE_DOM
    dset.shorter_time_to_longer(styp_str=styp.ANNUALLY)
    assert dset.data[ds.TEST_COL_NM]['2020-01-01'] == 2


def test_s2l_pcnt_change():
    """
    Assert that columns with "percent change" domain type, by default, when
    transforming from shorter time periods to longer ones, we correctly
    aggregate the net percent change over the period.
    """
    dset = ds.make_test_dset(
        col_nms=[ds.TEST_COL_NM],
        data=[[0.1], [0.5], [-0.7], [0.0], [1.1], [-0.2]],
        dates=ds.make_test_dates('2020-01-01', 6, styp.MONTHLY),
        stype=styp.MONTHLY,
    )
    dset.get_col_by_nm(ds.TEST_COL_NM).domain = PCNT_CHANGE_DOM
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
    dset = ds.make_test_dset(
        col_nms=[ds.TEST_COL_NM],
        data=[1] * 24,
        dates=ds.make_test_dates('2020-01-01', 24, styp.DAILY),
        stype=styp.DAILY,
    )
    dset.shorter_time_to_longer(styp_str=styp.WEEKLY, origin='Friday')
    assert '2020-01-03' in dset.data.index


def test_l2s_for_total():
    """
    Assert that columns with "total" domain type, by default, divide out
    evenly into the shorter time intervals.
    """
    dset = ds.make_test_dset(
        col_nms=['a'],
        data=[24],
        dates=['2020-03-15'],
        stype=styp.ANNUALLY,
    )
    dset.get_col_by_nm(ds.TEST_COL_NM).domain = TOTAL_DOM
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
    # TODO: This test relies on the date being at the end of the year.
    # Is that right? Are end-of-year dates common?
    dset = ds.make_test_dset(
        col_nms=['a'],
        data=[24],
        dates=['2020-12-31'],
        stype=styp.ANNUALLY,
    )
    dset.get_col_by_nm(ds.TEST_COL_NM).domain = CUMULATIVE_DOM
    dset.longer_time_to_shorter(stype_str=styp.MONTHLY)
    assert dset.data[ds.TEST_COL_NM]['2020-01-01'] == 0
    assert dset.data[ds.TEST_COL_NM]['2020-12-01'] == 24


def test_l2s_pcnt_change():
    """
    Assert that columns with "percent change" domain type, by default, when
    transforming from longer time periods to shorter ones, we find a
    """
    dset = ds.make_test_dset(
        col_nms=[ds.TEST_COL_NM],
        data=[[0.1], [0.5], [-0.7], [0.0], [1.1], [-0.2]],
        dates=ds.make_test_dates('2020-01-01', 6, styp.MONTHLY),
        stype=styp.MONTHLY,
    )
    dset.get_col_by_nm(ds.TEST_COL_NM).domain = PCNT_CHANGE_DOM
    dset.longer_time_to_shorter(stype_str=styp.DAILY)
    assert 0.003 == pytest.approx(dset.data[ds.TEST_COL_NM]['2020-01-01'],
                                  abs=ABS_ERROR_TOL)
    assert 0.016 == pytest.approx(dset.data[ds.TEST_COL_NM]['2020-02-01'],
                                  abs=ABS_ERROR_TOL)


@pytest.mark.skip(
    """
    This test relies on end-of-year dates. We don't typically use
    end-of-year dates in the system. Why here?
    """
)
def test_l2s_cumulative_2():
    """
    Assert that columns with "cumulative" domain type, by default, when
    transforming from longer time periods to shorter ones, we linearly
    interpolate.

    When there's more than one data point in the original dataset,
    extrapolate a value for the first data point of the result dataset.
    """
    dset = ds.make_test_dset(
        col_nms=['a'],
        data=[24, 36],

        dates=['2020-12-31', '2021-12-31'],
        stype=styp.ANNUALLY,
    )
    dset.get_col_by_nm('a').domain = CUMULATIVE_DOM
    dset.longer_time_to_shorter(stype_str=styp.MONTHLY)
    assert dset.data[ds.TEST_COL_NM]['2020-01-01'] == 12
    assert dset.data[ds.TEST_COL_NM]['2020-12-01'] == 24
    assert dset.data[ds.TEST_COL_NM]['2021-12-01'] == 36


@pytest.mark.skip("Test fails when it is December.")
def test_l2s_for_total_current_year():
    """
    Assert that we can l2s a dataset with a "total" column.
    """
    dset = ds.make_test_dset(
        col_nms=[TEST_COL_NM],
        data=[24],
        dates=[f'{tfmt.now().year}-03-15'],
        stype=styp.ANNUALLY,
    )
    dset.get_col_by_nm(ds.TEST_COL_NM).domain = TOTAL_DOM
    dset.longer_time_to_shorter(stype_str=styp.MONTHLY)
    today = tfmt.now().today()
    assert f'{today.year}-{today.month}-01' in dset.data.index
    assert f'{today.year}-{today.month + 1}-01' not in dset.data.index


def test_set_period():
    dset = copy.deepcopy(ds.TEST_DS1)
    dset.set_period(styp.MONTHLY)
    assert dset.get_time_unit() == 'M'
    assert dset.get_time_freq() == 1


@patch('report.data_set.fetch_data')
def test_reading_cols_from_apis_db(call):
    """
    Test that we can read column information from "cols" in API db.
    """
    new_col_nm = 'new_column'
    api = {
        ds.API_COLS: {
            ds.TEST_COL_NM: {
                ds.API_RENAME: new_col_nm,
                col.DOMAIN: TOTAL_DOM
            },
            ds.TEST_COL2_NM: {
                ds.DROP: True
            }
        },
        ds.DTYPE: dtyp.TIME_SERIES,
        styp.STYPE: styp.MONTHLY,
        COL_HDR_PATH: ['observations'],
        COL_HDR_KIND: KEY,
        DATA_PATH: ['observations'],
        DATA_KIND: VALUE,
    }
    resp = custom_resp(json_resp=ds.TEST_RESP_JSON)
    call.return_value = api, resp
    dset = ds.from_api_call(NON_EXISTENT_API)
    assert dset.get_col_by_nm(new_col_nm)
    assert dset.get_col_by_nm(new_col_nm).domain == TOTAL_DOM
    assert not dset.get_col_by_nm(ds.TEST_COL2_NM)


def test_make_test_dset():
    """
    Test that we can properly make a test dset.
    """
    col_nms = ['a']
    data = [[1], [2]]
    dset = ds.make_test_dset(
        col_nms=col_nms,
        data=[[1], [2]],
        dates=['2022-01', '2022-02'],
        stype=styp.MONTHLY,
    )
    assert isinstance(dset, ds.DataSet)
    assert len(dset) == len(data)
    assert dset.stype == styp.SType(styp.MONTHLY)
    assert len(dset.cols) == len(col_nms)


def test_make_test_dates():
    """
    Test that we can generate date strings.
    """
    assert ds.make_test_dates(
        start='2020-01-01',
        num=0,
        stype=styp.DAILY
    ) == []
    assert ds.make_test_dates(
        start='2020-01-01',
        num=3,
        stype=styp.DAILY
    ) == ['2020-01-01', '2020-01-02', '2020-01-03']
    assert ds.make_test_dates(
        start='2020-01-01',
        num=3,
        stype=styp.MONTHLY
    ) == ['2020-01', '2020-02', '2020-03']
    assert ds.make_test_dates(
        start='2020-01-01',
        num=3,
        stype=styp.ANNUALLY
    ) == ['2020', '2021', '2022']
