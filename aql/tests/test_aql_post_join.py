"""
Tests for aql_post_join code.
"""

import pytest

import datasource.missing_data as md
import report.data_set as ds
import aql.aql_entities as aent
import aql.aql_post_join as apj

TEST_TITLE = 'AQL Test Title'
# when your exec() needs a DataSet:
GOOD_DS_KWARGS = {aent.DS: aent.TEST_DATA_SET,
                  aent.DSS: [aent.TEST_DATA_SET]}

TEST_SORT_ORDER = apj.ASC

VALID_POST_JOIN_DICT = {apj.TITLE: 'Some name', apj.SORT: apj.ASC}


@pytest.fixture(scope='function')
def new_dset_w_nan():
    return ds.test_dset_w_nan()


@pytest.fixture(scope='function')
def new_start():
    return apj.Start('01/01/2020')


@pytest.fixture(scope='function')
def new_sort():
    return apj.Sort(TEST_SORT_ORDER)


@pytest.fixture(scope='function')
def new_missing_data_remove():
    return apj.MissingData(md.REMOVE)


@pytest.fixture(scope='function')
def new_missing_data_leave():
    return apj.MissingData(md.LEAVE)


@pytest.fixture(scope='function')
def new_missing_data_zero():
    return apj.MissingData(md.ZERO)


@pytest.fixture(scope='function')
def new_missing_data_next():
    return apj.MissingData(md.NEXT)


@pytest.fixture(scope='function')
def new_missing_data_prev():
    return apj.MissingData(md.PREV)


def test_miss_data_init():
    """
    We must construct this with a valid filter.
    """
    assert isinstance(apj.MissingData(apj.STRIP_NAN), apj.MissingData)


def test_miss_data_bad_init():
    """
    We must construct this with a valid filter.
    """
    with pytest.raises(ValueError):
        apj.MissingData('Not a filter')


def test_miss_data_exec(new_missing_data_remove):
    assert isinstance(new_missing_data_remove.exec(**GOOD_DS_KWARGS),
                      aent.DataSet)


def test_miss_data_exec_bad_kwargs(new_missing_data_remove):
    with pytest.raises(ValueError):
        new_missing_data_remove.exec(floobie='woobie', scooby='doo')


def test_miss_data_exec_zero(new_missing_data_zero, new_dset_w_nan):
    """
    This one should zero the NaN entry.
    """
    kwargs = {aent.DS: new_dset_w_nan,
              aent.DSS: [new_dset_w_nan]}
    new_ds = new_missing_data_zero.exec(**kwargs)
    assert new_ds.get_val(ds.TEST_COL_NM, ds.NAN_ROW) == 0.0


def test_miss_data_exec_prev(new_missing_data_prev, new_dset_w_nan):
    """
    This one should use the previous value for the NaN entry.
    """
    kwargs = {aent.DS: new_dset_w_nan,
              aent.DSS: [new_dset_w_nan]}
    new_ds = new_missing_data_prev.exec(**kwargs)
    # check that we got the previous entry:
    assert new_ds.get_val(ds.TEST_COL_NM, ds.NAN_ROW) == ds.NAN_TEST_VAL_PREV


def test_miss_data_exec_next(new_missing_data_next, new_dset_w_nan):
    """
    This one should use the next value for the NaN entry.
    """
    kwargs = {aent.DS: new_dset_w_nan,
              aent.DSS: [new_dset_w_nan]}
    new_ds = new_missing_data_next.exec(**kwargs)
    # check that we got the next entry:
    assert new_ds.get_val(ds.TEST_COL_NM, ds.NAN_ROW) == ds.NAN_TEST_VAL_NEXT


def test_miss_data_exec_leave(new_missing_data_leave, new_dset_w_nan):
    """
    This one should leave the dataset as is.
    """
    kwargs = {aent.DS: new_dset_w_nan,
              aent.DSS: [new_dset_w_nan]}
    new_ds = new_missing_data_leave.exec(**kwargs)
    assert new_ds == new_dset_w_nan


def test_miss_data_exec_remove(new_missing_data_remove, new_dset_w_nan):
    """
    This one should leave the dataset as is.
    """
    kwargs = {aent.DS: new_dset_w_nan,
              aent.DSS: [new_dset_w_nan]}
    old_len = len(new_dset_w_nan)
    new_ds = new_missing_data_remove.exec(**kwargs)
    # assert we removed at least one row:
    assert len(new_ds) < old_len


def test_orient_init():
    assert isinstance(apj.Orient(apj.DEF_ORIENT), apj.Orient)


def test_orient_bad_init():
    with pytest.raises(ValueError):
        apj.Orient('Not a valid orientation!')


def test_sort_init():
    assert isinstance(apj.Sort(apj.ASC), apj.Sort)


def test_sort_bad_init():
    with pytest.raises(ValueError):
        apj.Sort('Not a valid sort!')


def test_sort_exec(new_sort):
     new_ds = new_sort.exec(**GOOD_DS_KWARGS)
     assert isinstance(new_ds, aent.DataSet)
     assert new_ds.is_sorted(TEST_SORT_ORDER)


def test_sort_exec_bad_kwargs(new_sort):
    with pytest.raises(ValueError):
        new_sort.exec(floobie='woobie', scooby='doo')


def test_title_exec():
    title = apj.Title(TEST_TITLE)
    new_ds = title.exec(**GOOD_DS_KWARGS)
    assert isinstance(new_ds, aent.DataSet)
    assert new_ds.get_title() == TEST_TITLE


def test_title_exec_bad_kwargs():
    title = apj.Title(TEST_TITLE)
    with pytest.raises(ValueError):
        title.exec(floobie='woobie', scooby='doo')


def test_start_init():
    assert isinstance(apj.Start('01/01/2020'), apj.Start)


def test_start_bad_init():
    with pytest.raises(ValueError):
        apj.Start('66/66/2020')


def test_start_exec(new_start):
    assert isinstance(new_start.exec(**GOOD_DS_KWARGS), aent.DataSet)


def test_start_exec_bad_kwargs(new_start):
    with pytest.raises(ValueError):
        new_start.exec(floobie='woobie', scooby='doo')


"""
Tests of the parsing functions:
"""


def test_parse_title():
    assert isinstance(apj.parse_title('Gone with My Wind'), apj.Title)


def test_parse_missing_data():
    assert isinstance(apj.parse_missing_data(apj.TEST_MD),
                      apj.MissingData)


def test_parse_start():
    assert isinstance(apj.parse_start('01/01/2000'), apj.Start)


def test_parse_orient():
    assert isinstance(apj.parse_orient(apj.DEF_ORIENT), apj.Orient)


def test_parse_sort_asc():
    assert isinstance(apj.parse_sort(apj.ASC), apj.Sort)


def test_parse_sort_desc():
    assert isinstance(apj.parse_sort(apj.DESC), apj.Sort)


def test_parse_sort_bad_order():
    with pytest.raises(ValueError):
        apj.parse_sort('Not a sort order!')


def test_parse_post_join_instr():
    """
    We only know we should get *some* AQLObject back from a valid instruction.
    I would like to pick one instruction at random each time we test.
    But the valid parameters would change, so must devise a clever scheme for
    this!
    In the meantime, we'll just use title.
    """
    test_instr = apj.TITLE
    ret = apj.parse_post_join_instr(test_instr, 'Some name')
    print(f'{ret=}')
    assert isinstance(ret, aent.AQLObject)


def test_parse_post_join_bad_instr():
    """
    Make sure we get a ValueError for bad instructions.
    """
    with pytest.raises(ValueError):
        apj.parse_post_join_instr('Not an instruction!', 'Some name')


def test_parse_post_join():
    """
    A collection of post-join instructions should result from
    this parsing.
    """
    pj = apj.parse_post_join(VALID_POST_JOIN_DICT)
    assert isinstance(pj, apj.PostJoin)


def test_bad_parse_post_join():
    """
    A ValueError should result from this parsing.
    """
    with pytest.raises(ValueError):
        apj.parse_post_join({'a': 'very', 'bad': 'dict'})


