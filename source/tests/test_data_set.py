# Copyright © 2020 API MixMaster LLC. All rights reserved.

"""
This file contains the tests for the DataSet class.
"""
import json

import pandas as pd
import numpy as np

from source.common import TIME_SERIES, NAME
from source.data_set import DataSet, Col
from source.key.discover import get_common_pk_nm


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
