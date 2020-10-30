# Copyright © 2020 API MixMaster LLC. All rights reserved.

"""
This file contains the tests for the DataSet class.
"""
import pandas as pd

from source.common import TIME_SERIES
from source.data_set import DataSet, NAME
from source.key_maker import get_common_pk_nm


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
