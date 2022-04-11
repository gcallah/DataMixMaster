# Copyright 2020 API MixMaster LLC. All rights reserved.
import os
import pathlib
import copy

import pandas as pd
import pytest

from datasource.col import Col
import datasource.dtype as dtyp
import datasource.stype as styp
import datasource.primary_key as pk
import dataset.data_set as ds

TEST_DATA_DIR = pathlib.Path(os.getenv('TEST_DATA_DIR', '../test_data'))


def test_overlap_join():
    """
    Test joining two DataSets whose primary key overlaps somewhat,
    but not entirely.
    """
    common_pk_nm = pk.get_common_pk_nm(dtyp.TIME_SERIES, styp.DAILY)

    index = pd.date_range(start='1/1/2020',
                          periods=3,
                          freq=styp.DAILY,
                          name=common_pk_nm)
    data = [1, 2, 3]
    col_nms = ['val_1']

    df1 = pd.DataFrame(data=data, index=index, columns=col_nms)
    cols = [Col(name='a'), Col(name='b'), Col(name='c')]

    ds1 = ds.DataSet(name='test',
                     descr='test ds that starts on jan 1st 2020',
                     dtype=dtyp.TIME_SERIES,
                     stype=styp.DAILY,
                     cols=cols,
                     df=df1)

    index = pd.date_range(start='1/2/2020',
                          periods=3,
                          freq=styp.DAILY,
                          name=common_pk_nm)
    data = ['a', 'b', 'c']
    col_nms = ['val_2']

    df2 = pd.DataFrame(data=data, index=index, columns=col_nms)
    cols = [Col(name='a'), Col(name='b'), Col(name='c')]

    ds2 = ds.DataSet(name='test',
                     descr='test ds that starts on jan 2nd 2020',
                     dtype=dtyp.TIME_SERIES,
                     stype=styp.DAILY,
                     cols=cols,
                     df=df2)

    joined_ds = ds.join_cols([ds1, ds2])

    index = pd.date_range(start='1/1/2020', periods=4, freq=styp.DAILY)
    data = [[1, None], [2, 'a'], [3, 'b'], [None, 'c']]
    col_nms = ['val_1', 'val_2']

    correct_df = pd.DataFrame(data=data,
                              index=index,
                              columns=col_nms)

    assert joined_ds.data.equals(correct_df)


def test_join_cols_dont_repeat_title():
    """
    Test that if we join columns of two DataSets with the same name and/or
    descr then we don't repeat the name, descr.
    """
    dset1 = ds.from_csv_file(TEST_DATA_DIR / 'ds.csv')
    dset2 = ds.from_csv_file(TEST_DATA_DIR / 'ds.csv')
    dset = ds.join_cols([dset1, dset2])
    assert dset1.name not in dset.name.replace(dset1.name, "", 1)
    assert dset1.descr not in dset.name.replace(dset1.descr, "", 1)


def test_join_cols_with_repeat_names():
    """
    When we join columns, if two columns have the same name, make sure
    we rename these columns so they don't conflict and make sure the new
    names are updated wherever the column names are stored.
    """
    dset1 = ds.make_test_dset(
        col_nms=['a'],
        data=[[1], [2]],
        dates=ds.make_test_dates('2020-01-01', 2, styp.MONTHLY),
        stype=styp.MONTHLY,
    )
    dset1.name = 'first dset'
    dset2 = ds.make_test_dset(
        col_nms=['a'],
        data=[[3], [2]],
        dates=ds.make_test_dates('2020-01-01', 2, styp.MONTHLY),
        stype=styp.MONTHLY,
    )
    dset2.name = 'second dset'
    assert dset1.cols[0].name == dset2.cols[0].name
    dset = ds.join_cols([dset1, dset2])
    print(f'{dset=}')
    assert dset.cols[0].name != dset.cols[1].name
