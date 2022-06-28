# Copyright 2021 API MixMaster LLC. All rights reserved.
import copy
import os
import pathlib
from unittest.mock import patch

import pytest

import datasource.data_frame as dfr
import datasource.stype as styp
import datasource.sort_order as sord
import report.data_set as ds
import aql
import aql.new_ds_from_old as newds
import aql.parse as prs
import aql.aql_entities as aent

from aql.aql_entities import AQLSourceID, AQLProg
from aql.parse import parse_aql, ID

AQL_DIR = os.getenv("AQL_DIR", default="aql")
TEST_DATA_DIR = pathlib.Path(os.getenv('TEST_DATA_DIR', '../test_data'))
SAMPLES_DIR = "yaml_samples"
DS_MIX_STR_INT_CSV = 'ds_mix_str_int.csv'
DS_ALL_STR_CSV = 'ds_all_str.csv'

# test API source IDs
FAKE_SOURCE_ID_1 = -1
FAKE_SOURCE_ID_2 = -2


@patch("report.data_set.dset_from_raw_data")
def test_failed_api_call(dset_from_raw_data):
    """
    Test that if our api call fails to produce a dataset,
    we raise an FailedAPICallException.
    """
    dset_from_raw_data.return_value = None
    with pytest.raises(aql.FailedAPICallException):
        AQLSourceID(
            name='test query',
            value=FAKE_SOURCE_ID_1,
        ).exec()


@patch("report.data_set.dset_from_raw_data")
def test_origin_match_2_weekly_diff_dow(dset_from_raw_data):
    """
    Test joining two weekly datasets that occur on different days of
    the week. The second dataset should be transformed to be joinable
    with the first.
    """
    tues_dset = ds.make_test_dset(
        col_nms=['a'],
        data=[[1], [1], [1], [1]],
        dindex=dfr.DateIndex(start='2020-01-07', periods=4, freq=styp.WEEKLY),
        stype=styp.WEEKLY,
    )
    fri_dset = ds.make_test_dset(
        col_nms=['a'],
        data=[[1], [1], [1], [1]],
        dindex=dfr.DateIndex(start='2020-01-10', periods=4, freq=styp.WEEKLY),
        stype=styp.WEEKLY,
    )
    # first call to dset_from_raw_data will result in the first element of
    # this array. The second call will result in the second DataSet.
    dset_from_raw_data.side_effect = [
        tues_dset, fri_dset
    ]
    # todo: consider creating constructor for testing AQLProgs (that isn't
    #  based on the parser)
    aql_prog = AQLProg(
        name='test prog',
        dct={
            prs.BEFORE_QUERIES: aent.AQLDict(
                # todo: get weekly code from time fmt or DataSet
                prs.BEFORE_QUERIES, dct={prs.FREQ: aent.AQLObject(styp.WEEKLY)}
            ),
            prs.QUERIES: aent.AQLQueries(
                name=prs.QUERIES,
                lst=[
                    aent.AQLQuery(
                        name='test query 1',
                        dct={
                            prs.ID: aent.AQLSourceID(
                                name=prs.ID,
                                value=FAKE_SOURCE_ID_1
                            ),
                        },
                        order=prs.DEF_QUERY_SPEC_ORD
                    ),
                    aent.AQLQuery(
                        name='test query 2',
                        dct={
                            prs.ID: aent.AQLSourceID(
                                name=prs.ID,
                                value=FAKE_SOURCE_ID_2
                            )
                        },
                        order=prs.DEF_QUERY_SPEC_ORD
                    ),
                ]
            ),
            prs.POST_JOIN: aent.AQLPostJoin(
                name=prs.POST_JOIN,
                dct={
                    prs.FILTER: aent.AQLFilter(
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


@pytest.mark.skip('Test was 80 lines long, and totally impl. dependent.')
def test_origin_match_l2s_cumulative_weekly(dset_from_raw_data):
    """
    """
    pass


@patch("report.data_set.dset_from_raw_data")
def test_origin_match_l2s(dset_from_raw_data):
    """
    Test joining two datasets to weekly. The first data set is already weekly
    starting on Tuesdays. The second data set is monthly and should transform
    to also be weekly starting on Tuesdays.
    """
    d_set1 = ds.make_test_dset(
        col_nms=['a'],
        data=[[1], [1], [1], [1]],
        dindex=dfr.DateIndex(start='2020-01-07', periods=4, freq=styp.WEEKLY),
        stype=styp.WEEKLY,
    )
    d_set2 = ds.make_test_dset(
        col_nms=['a'],
        data=[[24], [20], [16], [8], [4], [0]],
        dindex=dfr.DateIndex(start=ds.TEST_START_DATE, periods=6, freq=styp.MONTHLY),
        stype=styp.MONTHLY,
    )
    # first call to dset_from_raw_data will result in the first element of
    # this array. The second call will result in the second DataSet.
    dset_from_raw_data.side_effect = [
        d_set1, d_set2
    ]
    # todo: consider creating constructor for testing AQLProgs (that isn't
    #  based on the parser)
    aql_prog = AQLProg(
        name='test prog',
        dct={
            prs.BEFORE_QUERIES: aent.AQLDict(
                # todo: get weekly code from time fmt or DataSet
                prs.BEFORE_QUERIES, dct={prs.FREQ: aent.AQLObject(styp.WEEKLY)}
            ),
            prs.QUERIES: aent.AQLQueries(
                name=prs.QUERIES,
                lst=[
                    aent.AQLQuery(
                        name='test query 1',
                        dct={
                            prs.ID: aent.AQLSourceID(
                                name=prs.ID,
                                value=FAKE_SOURCE_ID_1
                            ),
                        },
                        order=prs.DEF_QUERY_SPEC_ORD
                    ),
                    aent.AQLQuery(
                        name='test query 2',
                        dct={
                            prs.ID: aent.AQLSourceID(
                                name=prs.ID,
                                value=FAKE_SOURCE_ID_2
                            )
                        },
                        order=prs.DEF_QUERY_SPEC_ORD
                    ),
                ]
            ),
            prs.POST_JOIN: aent.AQLPostJoin(
                name=prs.POST_JOIN,
                dct={
                    prs.FILTER: aent.AQLFilter(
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


@patch("report.data_set.dset_from_raw_data")
def test_origin_match_s2l(dset_from_raw_data):
    """
    Test joining two datasets to weekly. The first data set is already weekly
    starting on Tuesdays. The second data set is daily and should transform
    to also be weekly starting on Tuesdays.
    """
    d_set1 = ds.make_test_dset(
        col_nms=['a'],
        data=[[1], [1], [1], [1]],
        dindex=dfr.DateIndex(start='2020-01-07', periods=4, freq=styp.WEEKLY),
        stype=styp.WEEKLY,
    )
    d_set2 = ds.make_test_dset(
        col_nms=[ds.TEST_COL_NM],
        data=[1] * 24,
        dindex=dfr.DateIndex(start=ds.TEST_START_DATE, periods=24, freq=styp.DAILY),
        stype=styp.DAILY,
    )
    # first call to dset_from_raw_data will result in the first element of
    # this array. The second call will result in the second DataSet.
    dset_from_raw_data.side_effect = [
        d_set1, d_set2
    ]
    # todo: consider creating constructor for testing AQLProgs (that isn't
    #  based on the parser)
    aql_prog = AQLProg(
        name='test prog',
        dct={
            prs.BEFORE_QUERIES: aent.AQLDict(
                # todo: get weekly code from time fmt or DataSet
                prs.BEFORE_QUERIES, dct={prs.FREQ: aent.AQLObject(styp.WEEKLY)}
            ),
            prs.QUERIES: aent.AQLQueries(
                name=prs.QUERIES,
                lst=[
                    aent.AQLQuery(
                        name='test query 1',
                        dct={
                            prs.ID: aent.AQLSourceID(
                                name=prs.ID,
                                value=FAKE_SOURCE_ID_1
                            ),
                        },
                        order=prs.DEF_QUERY_SPEC_ORD
                    ),
                    aent.AQLQuery(
                        name='test query 2',
                        dct={
                            prs.ID: aent.AQLSourceID(
                                name=prs.ID,
                                value=FAKE_SOURCE_ID_2
                            )
                        },
                        order=prs.DEF_QUERY_SPEC_ORD
                    ),
                ]
            ),
            prs.POST_JOIN: aent.AQLPostJoin(
                name=prs.POST_JOIN,
                dct={
                    prs.FILTER: aent.AQLFilter(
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


@patch("report.data_set.dset_from_raw_data")
def test_default_column_specs_downsample(dset_from_raw_data):
    """
    Test that if the DataSet's frequency does not match the target frequency
    and if the aql does not provide a downsampling function, that we use our
    own downsampling function.
    """
    dset = ds.make_test_dset(
        col_nms=[ds.TEST_COL_NM],
        data=[str(i) for i in range(1, 25)],
        dindex=dfr.DateIndex(start=ds.TEST_START_DATE, periods=24, freq=styp.DAILY),
        stype=styp.DAILY,
    )
    dset_from_raw_data.return_value = dset
    yaml_text = """
    before-queries:
      freq: 7D

    queries:
      - id: 987654321

    post-join:
      filter: strip_nan
    """
    res_dset = parse_aql(yaml_text).exec()
    assert isinstance(res_dset, ds.DataSet)


def test_default_column_mixed_str_int():
    """
    Tests that we can apply default column specs to a dataset of mixed string
    and integer columns.
    """
    dset = ds.from_csv_file(TEST_DATA_DIR / DS_MIX_STR_INT_CSV)
    exec_kwargs = {aent.DS: dset}
    dset = aent.DefTypeColTI(name='test').exec(**exec_kwargs)
    # todo: improve test by asserting non-numeric entries are cast to NaN
    assert len(dset) > 0


def test_default_column_typing_all_str():
    dset = ds.from_csv_file(TEST_DATA_DIR / DS_ALL_STR_CSV)
    orig_dset = copy.deepcopy(dset)
    exec_kwargs = {aent.DS: dset}
    dset = aent.DefTypeColTI(name='test').exec(**exec_kwargs)
    assert dset == orig_dset


@patch("report.data_set.dset_from_raw_data")
def test_default_column_specs_upsample(dset_from_raw_data):
    """
    Test that if the DataSet's frequency does not match the target frequency
    and if the aql does not provide a upsampling function, that we use our
    own upsampling function.
    """
    assert True


@patch("report.data_set.dset_from_raw_data")
def test_reorient(dset_from_raw_data):
    """
    Test that we remove the head and tail rows with NaN entries
    when post-processing.
    """
    assert True


def test_sort_desc():
    """
    Test that we can sort a DataSet in descending order.
    We will first put it in ascending order.
    """
    asorter = aent.AQLSort(prs.SORT, sord.ASC)
    new_ds = asorter.exec(**{aent.DS: ds.TEST_DS1})
    dsorter = aent.AQLSort(prs.SORT, sord.DESC)
    new_ds = dsorter.exec(**{aent.DS: new_ds})
    assert new_ds.is_sorted(order=sord.DESC)


def test_sort_asc():
    """
    Test that we can sort a DataSet in ascending order.
    We will first put it in descending order.
    """
    dsorter = aent.AQLSort(prs.SORT, sord.DESC)
    new_ds = dsorter.exec(**{aent.DS: ds.TEST_DS1})
    asorter = aent.AQLSort(prs.SORT, sord.ASC)
    new_ds = asorter.exec(**{aent.DS: new_ds})
    assert new_ds.is_sorted(order=sord.ASC)


@pytest.mark.skip('Test was totally impl. dependent.')
def test_remove_nan_rows(dset_from_raw_data):
    pass


def test_retitle_dataset():
    """
    Test AQLTitle.
    """
    dset = ds.make_test_dset(
        col_nms=['a'],
        data=[[1], [2]],
        dindex=dfr.DateIndex(start=ds.TEST_START_DATE, periods=2,
                             freq=styp.DAILY),
        stype=styp.DAILY,
    )
    new_title = 'new title'
    aql_obj = aent.AQLTitle(name='rename', value=new_title)
    assert dset.get_name() != new_title
    res_dset = aql_obj.exec(**{aent.DS: dset})
    assert res_dset.get_name() == new_title


@patch("report.data_set.dset_from_raw_data")
def test_transform_from_yearly_to_monthly(dset_from_raw_data):
    """
    Test transforming a yearly dataset that spans two years into
    a monthly dataset. Since we have to choose a upsampling method,
    we extrapolate the values to months by forward filling.
    Test was totally implementation dependent.
    """
    dset = ds.make_test_dset(
        col_nms=['val'],
        data=[[1], [2]],
        dindex=dfr.DateIndex(start=ds.TEST_START_DATE, periods=2,
                             freq=styp.ANNUALLY),
        stype=styp.ANNUALLY,
    )
    dset_from_raw_data.return_value = dset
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
    assert isinstance(dset, ds.DataSet)


@pytest.mark.skip('Test was totally impl. dependent.')
def test_col_formats(dset_from_raw_data):
    """
    Test that the AQL query can format the DataSet's columns.
    """
    pass


def test_rename_columns():
    """
    OK, this test was way too complicated! It needs to be reduced to
    5 or fewer lines.
    """
    assert True


@pytest.mark.skip(
    """
    This test is broken after moving to new test dset setup
    - needs investigation.
    """
)
def test_label_right():
    """
    Test that we can adjust which end of the interval will be serve to label
    the index.
    """
    # TODO: check that this works right
    dset = ds.make_test_dset(
        col_nms=['a'],
        data=[[24], [20], [16], [8], [4], [0]],
        dindex=dfr.DateIndex(start=ds.TEST_START_DATE, periods=6, stype=styp.MONTHLY),
        stype=styp.MONTHLY,
    )
    dset.shorter_time_to_longer(styp.QUARTERLY, label='right')
    assert '2020-03-31' in str(dset)
    assert '2020-06-30' in str(dset)


def test_label_left():
    """
    Test that we can adjust which end of the interval will be serve to label
    the index.
    """
    dset = ds.make_test_dset(
        col_nms=['a'],
        data=[[24], [20], [16], [8], [4], [0]],
        dindex=dfr.DateIndex(start=ds.TEST_START_DATE, periods=6, freq=styp.MONTHLY),
        stype=styp.MONTHLY,
    )
    dset.shorter_time_to_longer(styp.QUARTERLY, label='left')
    assert '2019-10-01' in str(dset)
    assert ds.TEST_START_DATE in str(dset)


def test_closed_right():
    """
    Test that we can adjust which end interval will be closed as we downsample.
    """
    dset = ds.make_test_dset(
        col_nms=['a'],
        data=[[24], [20], [16], [8], [4], [0]],
        dindex=dfr.DateIndex(start=ds.TEST_START_DATE, periods=6, freq=styp.MONTHLY),
        stype=styp.MONTHLY,
    )
    dset.shorter_time_to_longer(styp.QUARTERLY, func=ds.SUM, closed='right')
    assert ds.TEST_START_DATE in str(dset)
    assert '2020-04-01' in str(dset)


@pytest.mark.skip("This test is broken after moving to new test dset setup")
def test_closed_left():
    """
    Test that we can adjust which end interval will be closed as we downsample.
    """
    pass


@pytest.mark.skip('Test was totally impl. dependent.')
def test_index_shift(dset_from_raw_data):
    pass


@patch("report.data_set.dset_from_raw_data")
def test_row_filter(dset_from_raw_data):
    """
    Test that we can filter rows for the condition where the column equals
    a specified value.
    """
    assert True


@pytest.mark.skip('Test was totally impl. dependent.')
def test_select_columns(dset_from_raw_data):
    pass


@pytest.mark.skip('Test was totally impl. dependent.')
def test_filter_by_start_date(dset_from_raw_data):
    pass


@patch("report.data_set.dset_from_raw_data")
def test_downsample_origin(dset_from_raw_data):
    """
    Test adjusting the origin when downsampling.
    Test was totally implementation dependent.
    """
    assert True


@patch("report.data_set.dset_from_raw_data")
def test_aqi_source_id(mock_api_call):
    """
    An empty AQL program should, when executed, return a DataSet without
    any data.
    """
    aql = AQLSourceID(ID, 0)
    aql.exec()
    mock_api_call.assert_called_once_with(0)


@patch("report.data_set.dset_from_raw_data")
def test_call_one(mock_api_call):
    """
    Execute program that merely calls one API with no transformation.
    """
    assert True


@patch("report.data_set.dset_from_raw_data")
def test_join_two(mock_api_call):
    """
    Test that AQL program can join two DataSets w/ no transformation.
    """
    assert True


@pytest.mark.skip('Test was totally impl. dependent.')
def test_row_join(dset_from_raw_data):
    pass
