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
import report.data_set as ds

TEST_DATA_DIR = pathlib.Path(os.getenv('TEST_DATA_DIR', '../test_data'))


@pytest.mark.skip("Existing test was completely implementation dependent.")
def test_overlap_join():
    """
    Test joining two DataSets whose primary key overlaps somewhat,
    but not entirely.
    """
    assert True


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
