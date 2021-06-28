# Copyright © 2020 API MixMaster LLC. All rights reserved.

"""
This file contains the tests for the DataSet class.
"""
import json
from unittest.mock import patch

import pandas as pd
import numpy as np

from source.constants import (
    TIME_SERIES, NAME, BEG_MONTH, DTYPE, STYPE, DATA, QUARTER, WEEK
)
from source.data_set import (
    DataSet, Col, DATA_DESCR, DEF_ORDER, DROP_COLS,
    RENAME_COLS, DEF_DATA_DESCR
)
from source.key.name import get_common_pk_nm
from source.add_cols import ADD_COLS
from source.response_parser import (
    DATA_PATH, DATA_KIND, COL_HDR_PATH,
    COL_HDR_KIND, VALUE, KEY
)
from source.tests.utils import custom_resp

NON_EXISTENT_API = "-1"


def test_col_str():
    footnotes = {DATA_DESCR: DEF_DATA_DESCR}
    col = Col(name='a', type_='float64', footnotes=footnotes)
    col_str = str(col)

    assert 'a' in col_str
    assert 'float64' in col_str
    assert DATA_DESCR in col_str
    assert DEF_DATA_DESCR in col_str


def test_ds_str():
    index = pd.date_range(start='1/1/2020', periods=3, freq='1D')
    data = [[np.nan, 2, 'val1', pd.Timestamp('20200101')],
            [11.0, np.nan, 'val2', np.nan],
            [111.0, 222, np.nan, pd.Timestamp('20200102')]]

    col_nms = ['a', 'b', 'c', 'd']

    df = pd.DataFrame(data=data,
                      index=index,
                      columns=col_nms)

    cols = [Col(name='a', type_='float64'),
            Col(name='b', type_='Int64'),
            Col(name='c', type_='object'),
            Col(name='d', type_='datetime64[ns]')]

    our_headers = dict(mimetype="application/json")
    api_resp_headers = dict(mimetype="text/csv")

    ds = DataSet(
        name="hello world",
        descr="I'm here for my test.",
        dtype=TIME_SERIES,
        stype=BEG_MONTH,
        our_hdrs=our_headers,
        api_resp_hdrs=api_resp_headers,
        cols=cols,
        df=df
    )

    ds_str = str(ds)

    assert ds.name in ds_str
    assert ds.descr in ds_str
    assert ds.dtype in ds_str
    assert ds.stype in ds_str
    assert str(ds.our_hdrs) in ds_str
    assert str(ds.api_resp_hdrs) in ds_str
    assert str(ds.data) in ds_str

    for col in ds.cols:
        assert str(col) in ds_str


def test_to_json():
    """
    Testing whether to_json() really creates a dictionary.
    """
    ds = DataSet(name="hello world", descr="I'm here for my test.")
    assert type(ds.to_json()) is dict


def test_repr():
    """
    Make sure `__repr__()` returns a dictionary with NAME as a key.
    """
    ds = DataSet(name="hello world", descr="I'm here for my test.")
    assert NAME in repr(ds)


def test_len_no_data():
    """
    Testing whether DataSet's len works when it has no data at all.
    """
    ds = DataSet(name="hello world", descr="I'm here for my test.")
    assert len(ds) == 0


def test_len_w_data():
    """
    Test len method works when the DataSet has data.
    """
    common_pk_nm = get_common_pk_nm(TIME_SERIES, '1D')

    index = pd.date_range(start='1/1/2020',
                          periods=3,
                          freq='1D',
                          name=common_pk_nm)
    data = [1, 2, 3]
    col_nms = ['val_1']

    df1 = pd.DataFrame(data=data,
                       index=index,
                       columns=col_nms)

    ds1 = DataSet(name='test',
                  descr='test ds that starts on jan 1st 2020',
                  dtype=TIME_SERIES,
                  stype='1D',
                  df=df1)

    assert len(ds1) == len(data)


def test_from_json_retains_types():
    """
    Test that we correctly retain each column's datatype when constructing
    a dataset from json.

    One particular detail we test here is this. Pandas defaults integer columns
    to float if the column has a NaN entry. Even so, the column should be typed
    as an integer after all is said and done.
    """
    index = pd.date_range(start='1/1/2020', periods=3, freq='1D')
    data = [[np.nan, 2, 'val1', pd.Timestamp('20200101')],
            [11.0, np.nan, 'val2', np.nan],
            [111.0, 222, np.nan, pd.Timestamp('20200102')]]

    col_nms = ['a', 'b', 'c', 'd']

    df = pd.DataFrame(data=data,
                      index=index,
                      columns=col_nms)

    cols = [Col(name='a', type_='float64'),
            Col(name='b', type_='Int64'),
            Col(name='c', type_='object'),
            Col(name='d', type_='datetime64[ns]')]

    ds = DataSet(name='test',
                 descr='test transform from monthly to yearly',
                 dtype=TIME_SERIES,
                 stype='1D',
                 cols=cols,
                 df=df)

    ds_json = json.dumps(ds.to_json())

    ds = DataSet.from_json(ds_json)

    assert ds.data['a'].dtype.name == 'float64'
    assert ds.data['b'].dtype.name == 'Int64'
    assert ds.data['c'].dtype.name == 'object'
    assert ds.data['d'].dtype.name == 'datetime64[ns]'


def test_eq():
    """
    Test DataSet __eq__ method.
    """
    df1 = pd.DataFrame(data=[1, 2])
    df2 = df1.copy(deep=True)
    ds1 = DataSet(name="ds",
                  descr="test",
                  dtype=TIME_SERIES,
                  stype='7D',
                  cols=[Col(name='a', type_='float64', footnotes=dict())],
                  df=df1)

    ds2 = DataSet(name="ds",
                  descr="test",
                  dtype=TIME_SERIES,
                  stype='7D',
                  cols=[Col(name='a', type_='float64', footnotes=dict())],
                  df=df2)

    assert ds1 == ds2


def test_not_eq():
    """
    Test DataSet __eq__ method where two DS don't ==.
    """
    df1 = pd.DataFrame(
        columns=['a'],
        data=[1, 2],
        index=pd.date_range('2020-01-01', periods=2, freq='1M')
    )
    df2 = pd.DataFrame(
        columns=['a'],
        data=[3, 2],
        index=pd.date_range('2020-01-01', periods=2, freq='1M')
    )
    ds1 = DataSet(name="ds",
                  descr="test",
                  dtype=TIME_SERIES,
                  stype='7D',
                  cols=[Col(name='a', type_='float64', footnotes=dict())],
                  df=df1)

    ds2 = DataSet(name="ds",
                  descr="test",
                  dtype=TIME_SERIES,
                  stype='7D',
                  cols=[Col(name='a', type_='float64', footnotes=dict())],
                  df=df2)

    assert ds1 != ds2


@patch('source.data_set.call')
def test_user_supplied_column(call):
    """
    Test that the user can insert a column with a single, repeated entry.
    """
    api = {
        ADD_COLS: {
            "metal": "gold"
        },
        DTYPE: TIME_SERIES,
        STYPE: '1MS',
        COL_HDR_PATH: ['observations'],
        COL_HDR_KIND: KEY,
        DATA_PATH: ['observations'],
        DATA_KIND: VALUE,
    }
    resp = custom_resp(
        json_resp={"observations": [
            {"date": "2020-01-01",
             "col1": 1,
             "col2": 2
             },
            {"date": "2020-02-01",
             "col1": 3,
             "col2": 4
             }
        ]
        })

    call.return_value = api, resp

    ds = DataSet.from_api_call(NON_EXISTENT_API)

    assert set(ds.data.columns) == {"metal", "col1", "col2"}


@patch('source.data_set.call')
def test_weekly_json(call):
    """
    Test getting a quarterly time series json response.
    """
    api = {
        DTYPE: TIME_SERIES,
        STYPE: f'1{WEEK}',
        COL_HDR_PATH: ['observations'],
        COL_HDR_KIND: KEY,
        DATA_PATH: ['observations'],
        DATA_KIND: VALUE,
    }
    resp = custom_resp(
        json_resp=
        {"observations": [
            {"date": "2021-01-03",
             "col1": 1,
             "col2": 2
             },
            {"date": "2021-01-10",
             "col1": 3,
             "col2": 4
             }
        ]}
    )

    call.return_value = api, resp

    ds_json = DataSet.from_api_call(NON_EXISTENT_API).to_json()

    assert ds_json[DATA] == {
        '2021-01-03': {'col1': 1, 'col2': 2},
        '2021-01-10': {'col1': 3, 'col2': 4},
    }


@patch('source.data_set.call')
def test_quarterly_json(call):
    """
    Test getting a quarterly time series json response.
    """
    api = {
        DTYPE: TIME_SERIES,
        STYPE: f'1{QUARTER}',
        COL_HDR_PATH: ['observations'],
        COL_HDR_KIND: KEY,
        DATA_PATH: ['observations'],
        DATA_KIND: VALUE,
    }
    resp = custom_resp(
        json_resp={"observations": [
            {"date": "2020-01-01",
             "col1": 1,
             "col2": 2
             },
            {"date": "2020-04-01",
             "col1": 3,
             "col2": 4
             }
        ]
        })

    call.return_value = api, resp

    ds_json = DataSet.from_api_call(NON_EXISTENT_API).to_json()

    assert ds_json[DATA] == {
        '2020-01': {'col1': 1, 'col2': 2},
        '2020-04': {'col1': 3, 'col2': 4},
    }


@patch('source.data_set.call')
def test_drop_cols(call):
    """
    Test that the user can insert a column with a single, repeated entry.
    """
    api = {
        DROP_COLS: ['realtime_start', 'realtime_end', 'not-a-col-in-the-data'],
        DTYPE: TIME_SERIES,
        STYPE: '1MS',
        COL_HDR_PATH: ['observations'],
        COL_HDR_KIND: KEY,
        DATA_PATH: ['observations'],
        DATA_KIND: VALUE,
    }
    resp = custom_resp(
        json_resp={"observations": [
            {"date": "2020-01-01",
             "col1": 1,
             "col2": 2,
             "realtime_start": "2021-12-12",
             "realtime_end": "2021-12-12",
             },
            {"date": "2020-02-01",
             "col1": 3,
             "col2": 4,
             "realtime_start": "2021-12-12",
             "realtime_end": "2021-12-12",
             }
        ]
        })

    call.return_value = api, resp

    ds = DataSet.from_api_call(NON_EXISTENT_API)

    assert set(ds.data.columns) == {"col1", "col2"}


@patch('source.data_set.call')
def test_rename_cols(call):
    """
    Test that the user can rename columns in the API DB.
    """
    api = {
        RENAME_COLS: {
            'col1': 'new name 1',
            'col2': 'new name 2'
        },
        DTYPE: TIME_SERIES,
        STYPE: '1M',
        COL_HDR_PATH: ['observations'],
        COL_HDR_KIND: KEY,
        DATA_PATH: ['observations'],
        DATA_KIND: VALUE,
    }
    resp = custom_resp(
        json_resp={"observations": [
            {"date": "2020-01-01",
             "col1": 1,
             "col2": 2,
             },
            {"date": "2020-02-01",
             "col1": 3,
             "col2": 4,
             }
        ]
        })

    call.return_value = api, resp

    ds = DataSet.from_api_call(NON_EXISTENT_API)

    assert set(ds.data.columns) == {"new name 1", "new name 2"}


def test_data_set_copy():
    """
    Test that we can deep copy DataSets.
    """
    ds1 = DataSet(
        name='test',
        descr='test descr',
        tag='tag',
        dtype=TIME_SERIES,
        stype='1D',
        our_hdrs=dict(hdr='val'),
        api_resp_hdrs=dict(resp_code='things went well!'),
        cols=[Col(name='a'), Col(name='b')],
        df=pd.DataFrame(
            columns=['a', 'b'],
            index=pd.date_range(start='1/1/2020', periods=3, freq='1D'),
            data=[
                [1, 2],
                [3, 4],
                [5, 6]
            ]
        )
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
    col1 = Col(name='a',
               type_="object",
               footnotes={'fn1': 'squirrel',
                          'fn2': 'turtle'})
    col2 = Col(name='b',
               type_="int64",
               footnotes={'fn1': 'squirrel',
                          'fn2': 'turtle'})
    col3 = Col(name='a',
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
    ds = DataSet(name='test',
                 descr='test')
    assert ds.order == DEF_ORDER
