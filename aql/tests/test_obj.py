# Copyright 2021 API MixMaster LLC. All rights reserved.
import copy
import os
import pathlib
import traceback
import warnings
from unittest.mock import patch

import numpy as np
import pandas as pd
import pytest

import aql.new_ds_from_old as newds
import dataset.primary_key as pk
import dataset.constants as dsc
import dataset.data_set as ds
import dataset.stype as styp
import aql
import aql.parse as prs
import aql.obj as obj

from aql.obj import AQLSourceID, AQLProg
from aql.parse import parse_aql, ID
from dataset.data_set import Col
from dataset.response_parser import HORIZONTAL, VERTICAL
from aql.tests.decorators import force_external_calls

AQL_DIR = os.getenv("AQL_DIR", default="aql")
TEST_DATA_DIR = pathlib.Path(os.getenv('TEST_DATA_DIR', '../test_data'))
SAMPLES_DIR = "yaml_samples"
DS_MIX_STR_INT_CSV = 'ds_mix_str_int.csv'
DS_ALL_STR_CSV = 'ds_all_str.csv'

# test API source IDs
FAKE_SOURCE_ID_1 = -1
FAKE_SOURCE_ID_2 = -2


@patch("dataset.from_api_call")
def test_failed_api_call(from_api_call):
    """
    Test that if our api call fails to produce a dataset,
    we raise an FailedAPICallException.
    """
    from_api_call.return_value = None
    with pytest.raises(aql.FailedAPICallException):
        AQLSourceID(
            name='test query',
            value=FAKE_SOURCE_ID_1,
        ).exec()


@patch("dataset.from_api_call")
def test_origin_match_2_weekly_diff_dow(from_api_call):
    """
    Test joining two weekly datasets that occur on different days of
    the week. The second dataset should be transformed to be joinable
    with the first.
    """
    d_set1 = ds.get_test_dset(ds.TEST_DS_1W_TUES)
    d_set2 = ds.get_test_dset(ds.TEST_DS_1W_FRI)
    # first call to from_api_call will result in the first element of
    # this array. The second call will result in the second DataSet.
    from_api_call.side_effect = [
        d_set1, d_set2
    ]
    # todo: consider creating constructor for testing AQLProgs (that isn't
    #  based on the parser)
    aql_prog = AQLProg(
        name='test prog',
        dct={
            prs.BEFORE_QUERIES: obj.AQLDict(
                # todo: get weekly code from time fmt or DataSet
                prs.BEFORE_QUERIES, dct={prs.FREQ: obj.AQLObject(styp.WEEKLY)}
            ),
            prs.QUERIES: obj.AQLQueries(
                name=prs.QUERIES,
                lst=[
                    obj.AQLQuery(
                        name='test query 1',
                        dct={
                            prs.ID: obj.AQLSourceID(
                                name=prs.ID,
                                value=FAKE_SOURCE_ID_1
                            ),
                        },
                        order=prs.DEF_QUERY_SPEC_ORD
                    ),
                    obj.AQLQuery(
                        name='test query 2',
                        dct={
                            prs.ID: obj.AQLSourceID(
                                name=prs.ID,
                                value=FAKE_SOURCE_ID_2
                            )
                        },
                        order=prs.DEF_QUERY_SPEC_ORD
                    ),
                ]
            ),
            prs.POST_JOIN: obj.AQLPostJoin(
                name=prs.POST_JOIN,
                dct={
                    prs.FILTER: obj.AQLFilter(
                        name=prs.FILTER,
                        value=newds.FILTER_NAN
                    )
                }
            )
        },
        order=prs.DEF_PROG_EXEC_ORD
    )
    res_dset = aql_prog.exec()
    # if there's one ore more rows, it means the first and second datasets
    # found at least one date in common
    assert len(res_dset) > 0


@patch("dataset.from_api_call")
def test_origin_match_l2s_cumulative_weekly(from_api_call):
    """
    Test joining two datasets to weekly. The first data set is already weekly
    starting on Tuesdays. The second data set is monthly and should transform
    to also be weekly starting on Tuesdays. Additionally the 2nd dataset is
    has "cumulative" domain type.
    """
    d_set1 = ds.get_test_dset(ds.TEST_DS_1W_TUES)
    d_set2 = ds.get_test_dset(ds.TEST_DS_MONTHLY)
    d_set2.get_col(ds.TEST_COL_NM).domain_type = ds.CUMULATIVE
    # first call to from_api_call will result in the first element of
    # this array. The second call will result in the second DataSet.
    from_api_call.side_effect = [
        d_set1, d_set2
    ]
    # todo: consider creating constructor for testing AQLProgs (that isn't
    #  based on the parser)
    aql_prog = AQLProg(
        name='test prog',
        dct={
            prs.BEFORE_QUERIES: obj.AQLDict(
                # todo: get weekly code from time fmt or DataSet
                prs.BEFORE_QUERIES, dct={prs.FREQ: obj.AQLObject(styp.WEEKLY)}
            ),
            prs.QUERIES: obj.AQLQueries(
                name=prs.QUERIES,
                lst=[
                    obj.AQLQuery(
                        name='test query 1',
                        dct={
                            prs.ID: obj.AQLSourceID(
                                name=prs.ID,
                                value=FAKE_SOURCE_ID_1
                            ),
                        },
                        order=prs.DEF_QUERY_SPEC_ORD
                    ),
                    obj.AQLQuery(
                        name='test query 2',
                        dct={
                            prs.ID: obj.AQLSourceID(
                                name=prs.ID,
                                value=FAKE_SOURCE_ID_2
                            )
                        },
                        order=prs.DEF_QUERY_SPEC_ORD
                    ),
                ]
            ),
            prs.POST_JOIN: obj.AQLPostJoin(
                name=prs.POST_JOIN,
                dct={
                    prs.FILTER: obj.AQLFilter(
                        name=prs.FILTER,
                        value=newds.FILTER_NAN
                    )
                }
            )
        },
        order=prs.DEF_PROG_EXEC_ORD
    )
    res_dset = aql_prog.exec()
    # if there's one ore more rows, it means the first and second datasets
    # found at least one date in common
    assert len(res_dset) > 0


@patch("dataset.from_api_call")
def test_origin_match_l2s(from_api_call):
    """
    Test joining two datasets to weekly. The first data set is already weekly
    starting on Tuesdays. The second data set is monthly and should transform
    to also be weekly starting on Tuesdays.
    """
    d_set1 = ds.get_test_dset(ds.TEST_DS_1W_TUES)
    d_set2 = ds.get_test_dset(ds.TEST_DS_MONTHLY)
    # first call to from_api_call will result in the first element of
    # this array. The second call will result in the second DataSet.
    from_api_call.side_effect = [
        d_set1, d_set2
    ]
    # todo: consider creating constructor for testing AQLProgs (that isn't
    #  based on the parser)
    aql_prog = AQLProg(
        name='test prog',
        dct={
            prs.BEFORE_QUERIES: obj.AQLDict(
                # todo: get weekly code from time fmt or DataSet
                prs.BEFORE_QUERIES, dct={prs.FREQ: obj.AQLObject(styp.WEEKLY)}
            ),
            prs.QUERIES: obj.AQLQueries(
                name=prs.QUERIES,
                lst=[
                    obj.AQLQuery(
                        name='test query 1',
                        dct={
                            prs.ID: obj.AQLSourceID(
                                name=prs.ID,
                                value=FAKE_SOURCE_ID_1
                            ),
                        },
                        order=prs.DEF_QUERY_SPEC_ORD
                    ),
                    obj.AQLQuery(
                        name='test query 2',
                        dct={
                            prs.ID: obj.AQLSourceID(
                                name=prs.ID,
                                value=FAKE_SOURCE_ID_2
                            )
                        },
                        order=prs.DEF_QUERY_SPEC_ORD
                    ),
                ]
            ),
            prs.POST_JOIN: obj.AQLPostJoin(
                name=prs.POST_JOIN,
                dct={
                    prs.FILTER: obj.AQLFilter(
                        name=prs.FILTER,
                        value=newds.FILTER_NAN
                    )
                }
            )
        },
        order=prs.DEF_PROG_EXEC_ORD
    )
    res_dset = aql_prog.exec()
    # if there's one ore more rows, it means the first and second datasets
    # found at least one date in common
    assert len(res_dset) > 0


@patch("dataset.from_api_call")
def test_origin_match_s2l(from_api_call):
    """
    Test joining two datasets to weekly. The first data set is already weekly
    starting on Tuesdays. The second data set is daily and should transform
    to also be weekly starting on Tuesdays.
    """
    d_set1 = ds.get_test_dset(ds.TEST_DS_1W_TUES)
    d_set2 = ds.get_test_dset(ds.TEST_DS_DAILY)
    # first call to from_api_call will result in the first element of
    # this array. The second call will result in the second DataSet.
    from_api_call.side_effect = [
        d_set1, d_set2
    ]
    # todo: consider creating constructor for testing AQLProgs (that isn't
    #  based on the parser)
    aql_prog = AQLProg(
        name='test prog',
        dct={
            prs.BEFORE_QUERIES: obj.AQLDict(
                # todo: get weekly code from time fmt or DataSet
                prs.BEFORE_QUERIES, dct={prs.FREQ: obj.AQLObject(styp.WEEKLY)}
            ),
            prs.QUERIES: obj.AQLQueries(
                name=prs.QUERIES,
                lst=[
                    obj.AQLQuery(
                        name='test query 1',
                        dct={
                            prs.ID: obj.AQLSourceID(
                                name=prs.ID,
                                value=FAKE_SOURCE_ID_1
                            ),
                        },
                        order=prs.DEF_QUERY_SPEC_ORD
                    ),
                    obj.AQLQuery(
                        name='test query 2',
                        dct={
                            prs.ID: obj.AQLSourceID(
                                name=prs.ID,
                                value=FAKE_SOURCE_ID_2
                            )
                        },
                        order=prs.DEF_QUERY_SPEC_ORD
                    ),
                ]
            ),
            prs.POST_JOIN: obj.AQLPostJoin(
                name=prs.POST_JOIN,
                dct={
                    prs.FILTER: obj.AQLFilter(
                        name=prs.FILTER,
                        value=newds.FILTER_NAN
                    )
                }
            )
        },
        order=prs.DEF_PROG_EXEC_ORD
    )
    res_dset = aql_prog.exec()
    # if there's one ore more rows, it means the first and second datasets
    # found at least one date in common
    assert len(res_dset) > 0


@patch("dataset.from_api_call")
def test_default_column_specs_downsample(from_api_call):
    """
    Test that if the DataSet's frequency does not match the target frequency
    and if the aql does not provide a downsampling function, that we use our
    own downsampling function.
    """
    index = pd.date_range(start='2020-01-01', periods=24, freq=styp.DAILY)
    index.name = pk.get_common_pk_nm(dsc.TIME_SERIES, styp.DAILY)
    data = {'val': ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11',
                    '12', '13', '14', '15', '16', '17', '18', '19', '20', '21',
                    '22', '23', '24'],
            'fetch_date': '2021-01-01'}
    df = pd.DataFrame(data,
                      index=index)
    dset = ds.DataSet(name='test',
                      descr='test transform from monthly to yearly',
                      dtype=dsc.TIME_SERIES,
                      stype=styp.DAILY,
                      cols=[Col(col_nm) for col_nm in data],
                      df=df)
    from_api_call.return_value = dset
    yaml_text = f"""
    before-queries:
      freq: 7D

    queries:
      - id: 987654321

    post-join:
      filter: strip_nan
    """
    dset = parse_aql(yaml_text).exec()
    correct_index = pd.to_datetime(['2020-01-01', '2020-01-08', '2020-01-15',
                                    '2020-01-22'])
    correct_data = {'val': [4.0, 11.0, 18.0, 23.0],
                    'fetch_date': '2021-01-01'}
    print(f'{dset.data=}')
    correct_df = pd.DataFrame(data=correct_data,
                              index=correct_index)
    assert dset.data.equals(correct_df)


def test_default_column_mixed_str_int():
    """
    Tests that we can apply default column specs to a dataset of mixed string
    and integer columns.
    """
    dset = ds.from_csv_file(TEST_DATA_DIR / DS_MIX_STR_INT_CSV)
    exec_kwargs = {obj.DS: dset}
    dset = obj.DefTypeColTI(name='test').exec(**exec_kwargs)
    # todo: improve test by asserting non-numeric entries are cast to NaN
    assert len(dset) > 0


def test_default_column_typing_all_str():
    dset = ds.from_csv_file(TEST_DATA_DIR / DS_ALL_STR_CSV)
    orig_dset = copy.deepcopy(dset)
    exec_kwargs = {obj.DS: dset}
    dset = obj.DefTypeColTI(name='test').exec(**exec_kwargs)
    assert dset == orig_dset


@patch("dataset.from_api_call")
def test_default_column_specs_upsample(from_api_call):
    """
    Test that if the DataSet's frequency does not match the target frequency
    and if the aql does not provide a upsampling function, that we use our
    own upsampling function.
    """
    index = pd.date_range(
        start='1/1/2020', periods=2, freq='1Y'
    )
    data = ['1', '2']
    col_nms = ['val']
    cols = [
        Col(name='val')
    ]
    df = pd.DataFrame(data=data,
                      index=index,
                      columns=col_nms)
    dset = ds.DataSet(name='test',
                   descr='test transform from yearly to monthly',
                   dtype=dsc.TIME_SERIES,
                   stype=styp.ANNUALLY,
                   cols=cols,
                   df=df)
    from_api_call.return_value = dset
    yaml_text = """
    before-queries:
      freq: 1M
    queries:
      - id: 987654321
    """
    dset = parse_aql(yaml_text).exec()
    correct_index = pd.date_range(
        start='1/1/2020', periods=24, freq='1MS'
    )
    correct_data = [1.0, 1.0, 1.0, 1.0, 1.0, 1.0,
                    1.0, 1.0, 1.0, 1.0, 1.0, 1.0,
                    2.0, 2.0, 2.0, 2.0, 2.0, 2.0,
                    2.0, 2.0, 2.0, 2.0, 2.0, 2.0]
    correct_col_nms = ['val']
    correct_df = pd.DataFrame(data=correct_data,
                              index=correct_index,
                              columns=correct_col_nms)
    assert dset.data.equals(correct_df)


@patch("dataset.from_api_call")
def test_reduce(from_api_call):
    index = pd.date_range(start='1/1/2020', periods=3, freq=styp.MONTHLY)
    index.name = pk.get_common_pk_nm(dsc.TIME_SERIES, styp.MONTHLY)
    data = [[1, 2, 3],
            [11, 22, 33],
            [111, 222, 333]]
    col_nms = ['a', 'b', 'c']
    df = pd.DataFrame(data=data,
                      index=index,
                      columns=col_nms)
    ds1 = ds.DataSet(
        name="test ds",
        descr="test ds",
        tag="987654321",
        dtype=dsc.TIME_SERIES,
        stype=styp.MONTHLY,
        cols=[Col(name='a'), Col(name='b'), Col(name='c')],
        df=df
    )
    index2 = pd.date_range(start='1/1/2020', periods=3, freq=styp.MONTHLY)
    index2.name = pk.get_common_pk_nm(dsc.TIME_SERIES, styp.MONTHLY)
    data2 = [[1, 2, 3],
             [11, 22, 33],
             [111, 222, 333]]
    col_nms2 = ['a', 'b', 'c']
    df2 = pd.DataFrame(data=data2,
                       index=index2,
                       columns=col_nms2)
    ds2 = ds.DataSet(
        name="test ds",
        descr="test ds",
        tag="123456789",
        dtype=dsc.TIME_SERIES,
        stype=styp.MONTHLY,
        cols=[Col(name='a'), Col(name='b'), Col(name='c')],
        df=df2
    )
    from_api_call.side_effect = [
        ds1,
        ds2
    ]
    yaml_text = """
    queries:
      - id: 987654321
      - id: 123456789

    reduce:
      ids: [987654321, 123456789]
      func: add
    """
    res_ds = parse_aql(yaml_text).exec()
    crt_index = pd.date_range(start='1/1/2020', periods=3, freq=styp.MONTHLY)
    crt_index.name = pk.get_common_pk_nm(dsc.TIME_SERIES, styp.MONTHLY)
    crt_data = [[2, 4, 6],
                [22, 44, 66],
                [222, 444, 666]]
    crt_col_nms = ['a', 'b', 'c']
    crt_df = pd.DataFrame(data=crt_data,
                          index=crt_index,
                          columns=crt_col_nms)
    crt_ds = ds.DataSet(
        name="test ds + test ds",
        descr="test ds + test ds",
        tag="987654321",
        dtype=dsc.TIME_SERIES,
        stype=styp.MONTHLY,
        cols=[Col(name='a'), Col(name='b'), Col(name='c')],
        df=crt_df
    )
    assert res_ds == crt_ds


@patch("dataset.from_api_call")
def test_reorient(from_api_call):
    """
    Test that we remove the head and tail rows with NaN entries
    when post-processing.
    """
    index = pd.date_range(start='1/1/2020', periods=3, freq=styp.MONTHLY)
    data = [[1, 2, 3],
            [11, 22, 33],
            [111, 222, 333]]
    col_nms = ['a', 'b', 'c']
    df = pd.DataFrame(data=data,
                      index=index,
                      columns=col_nms)
    dset = ds.DataSet(name="test ds",
                      descr="test ds",
                      dtype=dsc.TIME_SERIES,
                      stype=styp.MONTHLY,
                      df=df,
                      orientation=HORIZONTAL,
                      cols=[Col(name=nm) for nm in col_nms],
    )
    from_api_call.return_value = dset
    yaml_text = """
    queries:
      - id: 987654321

    post-join:
      orient: vertical
    """
    dset = parse_aql(yaml_text).exec()
    assert dset.orientation == VERTICAL


def test_sort_desc():
    """
    Test that we can sort a DataSet in descending order.
    We will first put it in ascending order.
    """
    asorter = obj.AQLSort(prs.SORT, ds.ASC)
    new_ds = asorter.exec(**{obj.DS: ds.TEST_DS1})
    dsorter = obj.AQLSort(prs.SORT, ds.DESC)
    new_ds = dsorter.exec(**{obj.DS: new_ds})
    assert new_ds.is_sorted(order=ds.DESC)


def test_sort_asc():
    """
    Test that we can sort a DataSet in ascending order.
    We will first put it in descending order.
    """
    dsorter = obj.AQLSort(prs.SORT, ds.DESC)
    new_ds = dsorter.exec(**{obj.DS: ds.TEST_DS1})
    asorter = obj.AQLSort(prs.SORT, ds.ASC)
    new_ds = asorter.exec(**{obj.DS: new_ds})
    assert new_ds.is_sorted(order=ds.ASC)


@patch("dataset.from_api_call")
def test_remove_nan_rows(from_api_call):
    """
    Test that we remove the head and tail rows with NaN entries
    when post-processing.
    """
    index = pd.date_range(start='1/1/2020', periods=6, freq=styp.MONTHLY)
    # make entries floats because pandas will convert the columns with NaNs
    # to floats anyway
    data = [[1., np.nan, 3.],
            [11., 22., np.nan],
            [111., 222., 333.],
            [1111., 2222., 3333.],
            [11111., np.nan, 33333.],
            [np.nan, 222222., 333333.]]
    col_nms = ['a', 'b', 'c']
    df = pd.DataFrame(data=data,
                      index=index,
                      columns=col_nms)
    dset = ds.DataSet(name="test ds",
                      descr="test ds",
                      dtype=dsc.TIME_SERIES,
                      stype=styp.MONTHLY,
                      df=df,
                      cols=[Col(name=nm) for nm in col_nms],
    )
    from_api_call.return_value = dset
    yaml_text = """
    queries:
      - id: 987654321

    post-join:
      filter: strip_nan
    """
    dset = parse_aql(yaml_text).exec()
    correct_df = df.copy()[2:-2]
    assert dset.data.equals(correct_df)


@patch("dataset.from_api_call")
def test_rename_dataset(from_api_call):
    """
    Test that the AQL query can rename the joined DataSet's name.
    """
    index = pd.date_range(start='1/1/2020', periods=3, freq=styp.MONTHLY)
    data = [[1, 2, 3],
            [11, 22, 33],
            [111, 222, 333]]
    col_nms = ['a', 'b', 'c']
    df = pd.DataFrame(data=data,
                      index=index,
                      columns=col_nms)
    dset = ds.DataSet(name="my name shouldn't end up being this",
                      descr="test ds",
                      dtype=dsc.TIME_SERIES,
                      stype=styp.MONTHLY,
                      df=df,
                      cols=[Col(name=nm) for nm in col_nms],
    )
    from_api_call.return_value = dset
    title = 'I expect that you call me this.'
    yaml_text = f"""
    queries:
      - id: 987654321

    post-join:
      title: {title}
    """
    dset = parse_aql(yaml_text).exec()
    assert dset.name == title


@patch("dataset.from_api_call")
def test_transform_from_yearly_to_monthly(from_api_call):
    """
    Test transforming a yearly dataset that spans two years into
    a monthly dataset. Since we have to choose a upsampling method,
    we extrapolate the values to months by forward filling.

    # TODO: Start-Of-Month frequencies (e.g. '1YS') cause errors with
        upsampling. Need to fix.
    """
    index = pd.date_range(
        start='1/1/2020', periods=2, freq='1Y'
    )
    data = [1, 2]
    col_nms = ['val']
    cols = [
        Col(name='val')
    ]
    df = pd.DataFrame(data=data,
                      index=index,
                      columns=col_nms)
    dset = ds.DataSet(name='test',
                      descr='test transform from yearly to monthly',
                      dtype=dsc.TIME_SERIES,
                      stype=styp.ANNUALLY,
                      cols=cols,
                      df=df)
    from_api_call.return_value = dset
    yaml_text = """
    before-queries:
      freq: 1M
    queries:
      - id: 987654321
        cols:
          - name: val
            type: float64
            resample:
              func: ffill
    """
    dset = parse_aql(yaml_text).exec()
    correct_index = pd.date_range(
        start='1/1/2020', periods=24, freq='1MS'
    )
    correct_data = [1.0, 1.0, 1.0, 1.0, 1.0, 1.0,
                    1.0, 1.0, 1.0, 1.0, 1.0, 1.0,
                    2.0, 2.0, 2.0, 2.0, 2.0, 2.0,
                    2.0, 2.0, 2.0, 2.0, 2.0, 2.0]
    correct_col_nms = ['val']
    correct_df = pd.DataFrame(data=correct_data,
                              index=correct_index,
                              columns=correct_col_nms,
                              dtype='float64')
    assert dset.data.equals(correct_df)


@patch("dataset.from_api_call")
def test_col_formats(from_api_call):
    """
    Test that the AQL query can format the DataSet's columns.
    """
    index = pd.date_range(start='1/1/2020', periods=3, freq=styp.DAILY)
    index.name = pk.get_common_pk_nm(dsc.TIME_SERIES, styp.DAILY)
    data = [[.1, .2, .3],
            [.11, .22, .33],
            [.111, .222, .333]]
    col_nms = ['a', 'b', 'c']
    df = pd.DataFrame(data=data,
                      index=index,
                      columns=col_nms)
    cols = [Col(name=col_nm) for col_nm in col_nms]
    dset = ds.DataSet(name="test ds",
                      descr="test ds",
                      dtype=dsc.TIME_SERIES,
                      stype=styp.MONTHLY,
                      cols=cols,
                      df=df
    )
    from_api_call.return_value = dset
    yaml_text = """
    before-queries:
      freq: 7D

    queries:
      - id: 987654321
        cols:
          - name: a
            format: ".1%"
          - name: b
            format: ".1%"
          - name: c
            format: ".1%"
    """
    dset = parse_aql(yaml_text).exec()
    correct_data = [
        ['10.0%', '20.0%', '30.0%'],
        ['11.0%', '22.0%', '33.0%'],
        ['11.1%', '22.2%', '33.3%']
    ]
    correct_df = pd.DataFrame(data=correct_data,
                              index=index,
                              columns=col_nms)
    assert dset.data.equals(correct_df)


def test_rename_columns():
    """
    OK, this test was way too complicated! It needs to be reduced to
    5 or fewer lines.
    """
    assert True


def test_label_right():
    """
    Test that we can adjust which end of the interval will be serve to label
    the index.
    """
    dset = copy.deepcopy(ds.TEST_DS_MONTHLY)
    dset.shorter_time_to_longer(styp.QUARTERLY, label='right')
    assert '2020-03-31' in str(ds.TEST_DS_MONTHLY)
    assert '2020-06-30' in str(ds.TEST_DS_MONTHLY)


def test_label_left():
    """
    Test that we can adjust which end of the interval will be serve to label
    the index.
    """
    dset = copy.deepcopy(ds.TEST_DS_MONTHLY)
    dset.shorter_time_to_longer(styp.QUARTERLY, label='left')
    assert '2019-10-01' in str(dset)
    assert '2020-01-01' in str(dset)


def test_closed_right():
    """
    Test that we can adjust which end interval will be closed as we downsample.
    """
    dset = copy.deepcopy(ds.TEST_DS_MONTHLY)
    dset.shorter_time_to_longer(styp.QUARTERLY, func=ds.SUM, closed='right')
    assert '2020-01-01' in str(dset)
    assert '2020-04-01' in str(dset)


def test_closed_left():
    """
    Test that we can adjust which end interval will be closed as we downsample.
    """
    dset = copy.deepcopy(ds.TEST_DS_MONTHLY)
    dset.shorter_time_to_longer(styp.QUARTERLY, func=ds.SUM, closed='left')
    assert '2020-01-01' in str(dset)
    assert '2020-04-01' in str(dset)
    assert '2020-07-01' in str(dset)


@patch("dataset.from_api_call")
def test_index_shift(from_api_call):
    """
    Test adjusting the index by a timedelta.
    """
    index = pd.date_range(start='1/1/2020', periods=3, freq=styp.DAILY)
    index.name = pk.get_common_pk_nm(dsc.TIME_SERIES, styp.DAILY)
    data = [['1', '2', '3'],
            ['11', '22', '33'],
            ['111', '222', '333']]
    col_nms = ['a', 'b', 'c']
    df = pd.DataFrame(data=data,
                      index=index,
                      columns=col_nms)
    cols = [
        Col(name='a'),
        Col(name='b'),
        Col(name='c')
    ]
    dset = ds.DataSet(name='test',
                      descr='test transform from monthly to yearly',
                      dtype=dsc.TIME_SERIES,
                      stype=styp.DAILY,
                      cols=cols,
                      df=df)
    from_api_call.return_value = dset
    yaml_text = f"""
    queries:
      - id: 987654321
        index:
          shift: 1D
    """
    dset = parse_aql(yaml_text).exec()
    correct_index = pd.date_range(start='1/2/2020', periods=3, freq=styp.DAILY)
    correct_data = [['1', '2', '3'],
                    ['11', '22', '33'],
                    ['111', '222', '333']]
    correct_col_nms = ['a', 'b', 'c']
    correct_df = pd.DataFrame(data=correct_data,
                              index=correct_index,
                              columns=correct_col_nms)
    assert dset.data.equals(correct_df)


@patch("dataset.from_api_call")
def test_row_filter(from_api_call):
    """
    Test that we can filter rows for the condition where the column equals
    a specified value.
    """
    index = pd.date_range(start='1/1/2020', periods=3, freq=styp.DAILY)
    index.name = pk.get_common_pk_nm(dsc.TIME_SERIES, styp.DAILY)
    data = [['1', '2', '3'],
            ['11', '22', '33'],
            ['111', '222', '333']]
    col_nms = ['a', 'b', 'c']
    df = pd.DataFrame(data=data,
                      index=index,
                      columns=col_nms)
    cols = [
        Col(name='a'),
        Col(name='b'),
        Col(name='c')
    ]
    dset = ds.DataSet(name='test',
                      descr='test transform from monthly to yearly',
                      dtype=dsc.TIME_SERIES,
                      stype=styp.DAILY,
                      cols=cols,
                      df=df)
    from_api_call.return_value = dset
    yaml_text = f"""
    queries:
      - id: 987654321
        rows:
          - "b == '22'"
    """
    dset = parse_aql(yaml_text).exec()
    correct_index = pd.DatetimeIndex(['1/2/2020'])
    correct_data = [['11', '22', '33']]
    correct_col_nms = ['a', 'b', 'c']
    correct_df = pd.DataFrame(data=correct_data,
                              index=correct_index,
                              columns=correct_col_nms)
    assert dset.data.equals(correct_df)


@patch("dataset.from_api_call")
def test_select_columns(from_api_call):
    """
    Test that the AQL query can select columns to keep in the DataSet
    and exclude the others.
    """
    index = pd.date_range(start='1/1/2020', periods=3, freq=styp.DAILY)
    index.name = pk.get_common_pk_nm(dsc.TIME_SERIES, styp.DAILY)
    data = [[1, 2, 3],
            [11, 22, 33],
            [111, 222, 333]]
    col_nms = ['a', 'b', 'c']
    df = pd.DataFrame(data=data,
                      index=index,
                      columns=col_nms)
    cols = [
        Col(name='a'),
        Col(name='b'),
        Col(name='c')
    ]
    dset = ds.DataSet(name='test',
                      descr='test transform from monthly to yearly',
                      dtype=dsc.TIME_SERIES,
                      stype=styp.DAILY,
                      cols=cols,
                      df=df)
    from_api_call.return_value = dset
    yaml_text = f"""
    queries:
      - id: 987654321
        cols:
          - name: a
          - name: c
    """
    dset = parse_aql(yaml_text).exec()
    correct_index = pd.date_range(start='1/1/2020', periods=3, freq=styp.DAILY)
    correct_data = [[1, 3],
                    [11, 33],
                    [111, 333]]
    correct_col_nms = ['a', 'c']
    correct_df = pd.DataFrame(data=correct_data,
                              index=correct_index,
                              columns=correct_col_nms)
    assert dset.data.equals(correct_df)


@patch("dataset.from_api_call")
def test_filter_by_start_date(from_api_call):
    """
    Test that we can filter out rows earlier than the given start date.
    """
    index = pd.date_range(start='2020-01-01', periods=24, freq=styp.DAILY)
    index.name = pk.get_common_pk_nm(dsc.TIME_SERIES, styp.DAILY)
    data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12,
            13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24]
    col_nms = ['val']
    df = pd.DataFrame(data=data,
                      index=index,
                      columns=col_nms)
    cols = [
        Col(name='val')
    ]
    dset = ds.DataSet(name='test',
                      descr='test transform from monthly to yearly',
                      dtype=dsc.TIME_SERIES,
                      stype=styp.DAILY,
                      cols=cols,
                      df=df)
    from_api_call.return_value = dset
    start = '2020-01-12'
    yaml_text = f"""
    queries:
      - id: 987654321

    post-join:
      start: '{start}'
    """
    dset = parse_aql(yaml_text).exec()
    correct_index = pd.date_range(start=start, periods=13, freq=styp.DAILY)
    correct_data = [12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24]
    correct_col_nms = ['val']
    correct_df = pd.DataFrame(data=correct_data,
                              index=correct_index,
                              columns=correct_col_nms)
    assert dset.data.equals(correct_df)


@patch("dataset.from_api_call")
def test_downsample_origin(from_api_call):
    """
    Test adjusting the origin when downsampling.
    """
    index = pd.date_range(start='2020-01-01', periods=24, freq=styp.DAILY)
    index.name = pk.get_common_pk_nm(dsc.TIME_SERIES, styp.DAILY)
    data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12,
            13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24]
    col_nms = ['val']
    df = pd.DataFrame(data=data,
                      index=index,
                      columns=col_nms)
    cols = [
        Col(name='val')
    ]
    dset = ds.DataSet(name='test',
                 descr='test transform from monthly to yearly',
                 dtype=dsc.TIME_SERIES,
                 stype=styp.DAILY,
                 cols=cols,
                 df=df)
    from_api_call.return_value = dset
    origin = '2020-01-02'
    yaml_text = f"""
    before-queries:
      freq: 7D
      origin: '{origin}'

    queries:
      - id: 987654321
        cols:
          - name: val
            type: float64
            resample:
              func: mean
    """
    dset = parse_aql(yaml_text).exec()
    correct_index = pd.to_datetime(['2019-12-26', origin, '2020-01-09',
                                    '2020-01-16', '2020-01-23'])
    correct_data = [1.0, 5.0, 12.0, 19.0, 23.5]
    correct_col_nms = ['val']
    correct_df = pd.DataFrame(data=correct_data,
                              index=correct_index,
                              columns=correct_col_nms)
    assert dset.data.equals(correct_df)


@patch("dataset.from_api_call")
def test_transform_from_monthly_to_yearly(from_api_call):
    """
    Test transforming a monthly dataset that spans two years into
    a yearly dataset. Since we have to choose a downsampling method,
    we group the values per year by taking the mean.
    """

    index = pd.date_range(start='1/1/2020', periods=4, freq=styp.DAILY)
    data = [[1, 1], [2, 2], [3, 3], [4, 4]]
    col_nms = ['val', 'val2']
    cols = [
        Col(name='val'),
        Col(name='val2')
    ]
    df = pd.DataFrame(data=data,
                      index=index,
                      columns=col_nms)
    df.index.name = pk.get_common_pk_nm(dsc.TIME_SERIES, styp.DAILY)
    dset = ds.DataSet(name='test',
                   descr='test transform from monthly to yearly',
                   dtype=dsc.TIME_SERIES,
                   stype=styp.DAILY,
                   cols=cols,
                   df=df)
    from_api_call.return_value = dset
    yaml_text = """
    before-queries:
      freq: 2D
    queries:
      - id: 987654321
        cols:
          - name: val
            type: float64
            resample:
              func: mean
          - name: val2
            type: float64
            resample:
              func: min
    """
    aql = parse_aql(yaml_text)
    dset = aql.exec()
    correct_index = pd.date_range(start='1/1/2020', periods=2, freq='2D')
    correct_data = [[1.5, 1.0], [3.5, 3.0]]
    correct_col_nms = ['val', 'val2']
    correct_df = pd.DataFrame(data=correct_data,
                              index=correct_index,
                              columns=correct_col_nms)
    assert dset.data.equals(correct_df)


@pytest.mark.skip(
    "Skip until we create prod-like test DB and use it here."
)
@force_external_calls
def test_yaml_samples(client):
    """
    Parse and execute yaml sample files. Warn about any that fail.
    """
    dir_path = pathlib.Path(AQL_DIR) / SAMPLES_DIR
    for file in dir_path.glob('*.yaml'):
        aql_prog = parse_aql(file.read_text())
        # TODO: warn if external call fails, fail when our internal logic
        # raises an exception
        try:
            aql_prog.exec()
        except:  # noqa
            warnings.warn(f"AQL query {file.name} failed to execute: "
                          f"{traceback.print_exc()}")


@patch("dataset.from_api_call")
def test_aqi_source_id(mock_api_call):
    """
    An empty AQL program should, when executed, return a DataSet without
    any data.
    """
    aql = AQLSourceID(ID, 0)
    aql.exec()
    mock_api_call.assert_called_once_with(0)


@patch("dataset.from_api_call")
def test_call_one(mock_api_call):
    """
    Execute program that merely calls one API with no transformation.
    """
    correct_ds = ds.DataSet(
        name='test_call_one',
        descr='test_call_one',
        cols=[Col(name='a'), Col(name='b')],
        df=pd.DataFrame(
            index=pd.date_range(start='1/1/2020', periods=2, freq='1YS'),
            columns=['a', 'b'],
            data=[[1, 2],
                  [3, 4]]
        )
    )
    mock_api_call.return_value = correct_ds

    aql_yaml = """
    consts:
      &NO_CHANGE null

    queries:
      - "id": 15
    """

    aql_prog = parse_aql(aql_yaml)

    dset = aql_prog.exec()
    assert dset == correct_ds


@patch("dataset.from_api_call")
def test_join_two(mock_api_call):
    """
    Test that AQL program can join two DataSets w/ no transformation.
    """
    ds1 = ds.DataSet(
        name='ds1',
        descr='ds1',
        dtype=dsc.TIME_SERIES,
        stype='1YS',
        cols=[Col(name='a'), Col(name='b')],
        df=pd.DataFrame(
            index=pd.date_range(start='1/1/2020', periods=2, freq='1YS'),
            columns=['a', 'b'],
            data=[[1, 2],
                  [3, 4]]
        )
    )
    ds1.data.index.name = pk.get_common_pk_nm(ds1.dtype, ds1.stype)

    ds2 = ds.DataSet(
        name='ds2',
        descr='ds2',
        dtype=dsc.TIME_SERIES,
        stype='1YS',
        cols=[Col(name='c'), Col(name='d')],
        df=pd.DataFrame(
            index=pd.date_range(start='1/1/2020', periods=2, freq='1YS'),
            columns=['c', 'd'],
            data=[['w', 'x'],
                  ['y', 'z']]
        )
    )
    ds2.data.index.name = pk.get_common_pk_nm(ds2.dtype, ds2.stype)
    mock_api_call.side_effect = [ds1, ds2]

    aql_yaml = """
    consts:
      &NO_CHANGE null

    queries:
      - "id": 5
      - "id": 6
    """
    aql_prog = parse_aql(aql_yaml)
    dset = aql_prog.exec()
    correct_ds = ds.DataSet(
        name='ds1 + ds2',
        descr='ds1 + ds2',
        dtype=dsc.TIME_SERIES,
        stype='1YS',
        cols=[Col(name='a'), Col(name='b'), Col(name='c'), Col(name='d')],
        df=pd.DataFrame(
            index=pd.date_range(start='1/1/2020', periods=2, freq='1YS'),
            columns=['a', 'b', 'c', 'd'],
            data=[[1, 2, 'w', 'x'],
                  [3, 4, 'y', 'z']]
        )
    )
    assert dset == correct_ds


@patch("dataset.from_api_call")
def test_row_join(from_api_call):
    """
    Test that we can perform a row join.
    """
    aql = parse_aql("""
    consts:
      &NO_CHANGE null

    queries:
      - id: 0
      - id: 1

    join:
      row-joins:
        - [0, 1]
    """)

    ds1 = ds.DataSet(
        name="ds1",
        descr="first ds",
        tag="0",
        cols=[Col(name='a'), Col(name='b')],
        df=pd.DataFrame(
            columns=['a', 'b'],
            data=[[1, 2], [3, 4]]
        )
    )
    ds2 = ds.DataSet(
        name="ds2",
        descr="second ds",
        tag="1",
        cols=[Col(name='a'), Col(name='b')],
        df=pd.DataFrame(
            columns=['a', 'b'],
            data=[[5, 6], [7, 8]]
        )
    )
    # first call to from_api_call will result in the first element of
    # this array. The second call will result in the second DataSet.
    from_api_call.side_effect = [
        ds1, ds2
    ]
    dset = aql.exec()

    correct_ds = ds.DataSet(
        name="ds1 + ds2",
        descr="first ds + second ds",
        cols=[Col(name='a'), Col(name='b')],
        df=pd.DataFrame(
            columns=['a', 'b'],
            data=[[1, 2], [3, 4], [5, 6], [7, 8]]
        )
    )

    assert dset == correct_ds
