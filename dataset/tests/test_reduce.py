# Copyright © 2020 API MixMaster LLC. All rights reserved.
"""
Tests reduce.py
"""
import pytest

import pandas as pd

from exceptions.exceptions import (
    DTypeMismatchError, STypeMismatchError,
    BadQueryError
)
from datasource.col import Col, SOURCE, DATA_DESCR
import datasource.stype as styp
import dataset.constants as dsc
import datasource.primary_key as pk
import dataset.data_set as ds
from dataset.data_set import DataSet
from dataset.reduce import reduce, ADD, reduce_cols


def test_reduce_mismatched_dtypes():
    """
    Test that we raise an error when we try to reduce DataSets with different
    dtypes.
    """
    ds1 = DataSet(name='ds1',
                  descr='ds1',
                  dtype=dsc.TIME_SERIES,
                  stype=styp.DAILY)
    ds2 = DataSet(name='ds2',
                  descr='ds2',
                  dtype=dsc.GEOGRAPHIC)
    with pytest.raises(DTypeMismatchError):
        reduce([ds1, ds2], ['1', '2'], ADD)


@pytest.mark.skip("What is this 2D?")
def test_reduce_mismatched_stypes():
    """
    Test that we raise an error when we try to reduce DataSets with unequal
    stypes.
    """
    ds1 = DataSet(name='ds1',
                  descr='ds1',
                  tag='1',
                  dtype=dsc.TIME_SERIES,
                  stype=styp.DAILY)
    ds3 = DataSet(name='ds2',
                  descr='ds2',
                  tag='2',
                  dtype=dsc.TIME_SERIES,
                  stype='2D')
    with pytest.raises(STypeMismatchError):
        reduce([ds1, ds3], ['1', '2'], ADD)


def test_reduce():
    """
    Tests that we can take several DataSets, group rows from each DataSet on a
    key, and perform a reduce operation on each group
    """
    index = pd.date_range(start='1/1/2020', periods=3, freq=styp.DAILY)
    index.name = pk.get_common_pk_nm(dsc.TIME_SERIES, styp.DAILY)
    data1 = [[1, 2],
             [1, 2],
             [1, 2]]
    col_nms = ['a', 'b']
    ds1 = DataSet(
        name='ds1',
        descr='ds1',
        tag='1',
        dtype=dsc.TIME_SERIES,
        stype=styp.DAILY,
        cols=[Col(name='a'), Col(name='b')],
        df=pd.DataFrame(data=data1,
                        index=pd.date_range(start='1/1/2020',
                                            periods=3,
                                            freq=styp.DAILY),
                        columns=col_nms)
    )
    data2 = [[7, 1],
             [-1, 5]]
    ds2 = DataSet(
        name='ds2',
        descr='ds2',
        tag='2',
        dtype=dsc.TIME_SERIES,
        stype=styp.DAILY,
        cols=[Col(name='a'), Col(name='b')],
        df=pd.DataFrame(data=data2,
                        index=pd.date_range(start='1/1/2020',
                                            periods=2,
                                            freq='2D'),
                        columns=col_nms)
    )
    dset = reduce([ds1, ds2], tags=['1', '2'], func=ADD)[0]
    correct_ds = DataSet(
        name='ds1 + ds2',
        descr='ds1 + ds2',
        dtype=dsc.TIME_SERIES,
        stype=styp.DAILY,
        cols=[Col(name='a'), Col(name='b')],
        df=pd.DataFrame(data=[[8.0, 3.0],
                              [1.0, 2.0],
                              [0.0, 7.0]],
                        index=index.copy(),
                        columns=col_nms)
    )
    assert dset == correct_ds


def test_reduce_cols():
    """
    Tests that we can reduce columns so that columns with the same name are
    de-duplicated and their footnotes are merged.
    """
    cols = [
        Col(name='a', footnotes={SOURCE: 'source 1'}),
        Col(name='b', footnotes={SOURCE: 'source 2'}),
        Col(name='a', footnotes={SOURCE: 'source 3'}),
        Col(name='a'),
        Col(name='b', footnotes={DATA_DESCR: 'descr 1'})
    ]
    assert reduce_cols(cols) == [
        Col(name='a', footnotes={SOURCE: 'source 1 + source 3'}),
        Col(name='b', footnotes={SOURCE: 'source 2', DATA_DESCR: 'descr 1'}),
    ]


def test_reduce_cols_diff_type():
    """
    Tests that reducing columns of different type throws an error.
    TODO: make pythonic automatic typecasting possible for some types
      (e.g.) float + int == float
    """
    cols = [
        Col(name='a', type_='int64'),
        Col(name='a', type_='float64')
    ]
    with pytest.raises(BadQueryError):
        reduce_cols(cols)
