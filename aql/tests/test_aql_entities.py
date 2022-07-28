# Copyright 2021 API MixMaster LLC. All rights reserved.
import pytest

import aql.aql_entities as aent

TEST_NAME = 'AQL test object'
TEST_TITLE = 'AQL Test Title'
TEST_DICT = {TEST_NAME: aent.AQLObject(TEST_NAME)}
TEST_ORDER = [TEST_NAME]
# Every instance of AQLProg gets a JOIN component.
TEST_PROG_ORDER = [aent.JOIN, TEST_NAME]
TEST_OBJ = aent.AQLObject(TEST_NAME)
TEST_AQL_DICT = aent.AQLDict('A dict obj', TEST_DICT)

TEST_SORT_ORDER = aent.ASC

# when your exec() needs a DataSet:
GOOD_DS_KWARGS = {aent.DS: aent.TEST_DATA_SET,
                  aent.DSS: [aent.TEST_DATA_SET]}


@pytest.fixture(scope='function')
def new_start():
    return aent.Start('Start', '01/01/2020')


@pytest.fixture(scope='function')
def new_sort():
    return aent.Sort('sort', TEST_SORT_ORDER)


@pytest.fixture(scope='function')
def new_missing_data():
    return aent.MissingData(aent.STRIP_NAN)


@pytest.fixture(scope='function')
def new_col_spec():
    return aent.ColSpec(TEST_NAME,
                        {aent.NAME: aent.NameTI('name', aent.TEST_COL_NM)})


@pytest.fixture(scope='function')
def new_name_ti():
    return aent.NameTI('name', aent.TEST_COL_NM)


@pytest.fixture(scope='function')
def new_aql_obj():
    return aent.AQLObject(TEST_NAME)


@pytest.fixture(scope='function')
def new_index_spec():
    return aent.IndexSpec(TEST_NAME, {'shift': GOOD_INDEX_SHIFT})


@pytest.fixture(scope='function')
def new_def_col_specs():
    return aent.DefaultColSpecs(TEST_NAME)


@pytest.fixture(scope='function')
def new_def_type_col():
    return aent.DefaultTypeCol(TEST_NAME)


def test_aql_obj_init():
    assert isinstance(aent.AQLObject(TEST_NAME), aent.AQLObject)


def test_aql_obj_bad_init():
    """
    name not a string? punt!
    """
    with pytest.raises(TypeError):
        aent.AQLObject(453)


def test_aql_obj_str(new_aql_obj):
    assert isinstance(str(new_aql_obj), str)


def test_aql_obj_eq(new_aql_obj):
    assert new_aql_obj == aent.AQLObject(TEST_NAME)


def test_aql_obj_exec(new_aql_obj):
    assert new_aql_obj.exec() is not None


def test_aql_dict_init():
    assert isinstance(aent.AQLDict(TEST_NAME, TEST_DICT), aent.AQLDict)


def test_aql_dict_bad_init():
    """
    components not a dict? punt!
    """
    with pytest.raises(TypeError):
        aent.AQLDict(TEST_NAME, 453)


def test_aql_dict_exec():
    exec_res = TEST_AQL_DICT.exec()
    for key in exec_res:
        assert exec_res[key] is not None


def test_aql_pipe_dict_init():
    assert isinstance(aent.PipelineAQLDict(TEST_NAME, TEST_DICT, TEST_ORDER),
                      aent.PipelineAQLDict)


def test_aql_pipe_dict_init_bad_list():
    with pytest.raises(TypeError):
        aent.PipelineAQLDict(TEST_NAME, TEST_DICT, 'Not a list!')


def test_aql_pipe_dict_init_bad_len():
    """
    We can't have more components than orders.
    """
    with pytest.raises(ValueError):
        aent.PipelineAQLDict(TEST_NAME, TEST_DICT, [])


def test_aql_pipe_dict_exec():
    """
    Every component should be execed, and get its own entry in result.
    """
    ap = aent.PipelineAQLDict(TEST_NAME, TEST_DICT, TEST_ORDER)
    result = ap.exec()
    for key in TEST_DICT:
        assert key in result


def test_aql_field_exec():
    """
    These objects, when exec'ed, return their value.
    """
    af = aent.AQLField(TEST_NAME, 'arbitrary value')
    assert af.exec() == 'arbitrary value'


def test_aql_list_init():
    assert isinstance(aent.AQLList(TEST_NAME, [TEST_OBJ, TEST_OBJ, TEST_OBJ]),
                      aent.AQLList)


def test_aql_list_len():
    components = [TEST_OBJ, TEST_OBJ, TEST_OBJ]
    assert len(aent.AQLList(TEST_NAME, components)) == len(components)


def test_aql_list_init_bad_not_list():
    with pytest.raises(TypeError):
        aent.AQLList(TEST_NAME, TEST_DICT)


def test_aql_list_init_bad_list_item():
    with pytest.raises(TypeError):
        aent.AQLList(TEST_NAME, [TEST_OBJ, 17, TEST_OBJ])


def test_aql_list_exe():
    al = aent.AQLList(TEST_NAME, [TEST_OBJ, TEST_OBJ])
    assert isinstance(al.exec(), list)


def test_aql_prog_init():
    assert isinstance(aent.AQLProg(TEST_NAME, TEST_DICT, TEST_PROG_ORDER),
                      aent.AQLProg)


def test_aql_prog_init_bad_order():
    """
    TEST_ORDER will be missing JOIN.
    """
    with pytest.raises(ValueError):
        aent.AQLProg(TEST_NAME, TEST_DICT, TEST_ORDER)


def test_aql_prog_exec():
    ap = aent.AQLProg(TEST_NAME, {}, TEST_PROG_ORDER)
    assert isinstance(ap.exec(), aent.DataSet)


def test_aql_query_init_bad_comp():
    with pytest.raises(ValueError):
        aent.AQLQuery(TEST_NAME, TEST_DICT)


def test_shift_index_init1():
    assert isinstance(aent.IndexShift(TEST_NAME, '1M'),
                      aent.IndexShift)


def test_shift_index_init2():
    assert isinstance(aent.IndexShift(TEST_NAME, '-1M'),
                      aent.IndexShift)


def test_shift_index_init3():
    assert isinstance(aent.IndexShift(TEST_NAME, '377Q'),
                      aent.IndexShift)


def test_shift_index_init_bad_shift1():
    """
    Extra trailing chars.
    """
    with pytest.raises(ValueError):
        aent.IndexShift(TEST_NAME, '1MM')


def test_shift_index_init_bad_shift2():
    """
    Missing a frequency.
    """
    with pytest.raises(ValueError):
        aent.IndexShift(TEST_NAME, 'Q')


def test_shift_index_init_bad_shift3():
    """
    Missing a unit.
    """
    with pytest.raises(ValueError):
        aent.IndexShift(TEST_NAME, '377')


GOOD_INDEX_SHIFT = aent.IndexShift('IndexShift', '1M')


def test_index_spec_init():
    assert isinstance(aent.IndexSpec(TEST_NAME, {'shift': GOOD_INDEX_SHIFT}),
                      aent.IndexSpec)


def test_index_spec_bad_init():
    with pytest.raises(TypeError):
        aent.IndexSpec(TEST_NAME, {'shift': 'Something bad!'})


def test_index_spec_bad_exec1(new_index_spec):
    """
    Test exec() missing a 'DS' key value.
    """
    with pytest.raises(ValueError):
        new_index_spec.exec(floobie='woobie', scooby='doo')


def test_index_spec_bad_exec2(new_index_spec):
    """
    exec() 'DS' key value does not point to a DataSet.
    """
    kwargs = {aent.DS: 'Not a DataSet!'}
    with pytest.raises(TypeError):
        new_index_spec.exec(**kwargs)


def test_index_spec_exec(new_index_spec):
    kwargs = {aent.DS: aent.TEST_DATA_SET}
    assert isinstance(new_index_spec.exec(**kwargs), aent.DataSet)


def test_default_col_specs_exec(new_def_col_specs):
    """
    We have a proper DataSet in kwargs.
    """
    assert isinstance(new_def_col_specs.exec(**GOOD_DS_KWARGS), aent.DataSet)


def test_default_col_specs_bad_exec1(new_def_col_specs):
    """
    No DS key in kwargs.
    """
    with pytest.raises(ValueError):
        new_def_col_specs.exec(floobie='woobie', scooby='doo')


def test_default_col_specs_bad_exec2(new_def_col_specs):
    """
    DS key value is not a DataSet.
    """
    kwargs = {aent.DS: 'Not a DataSet!'}
    with pytest.raises(TypeError):
        new_def_col_specs.exec(**kwargs)


def test_default_type_col_exec(new_def_type_col):
    assert isinstance(new_def_type_col.exec(**GOOD_DS_KWARGS), aent.DataSet)


def test_default_type_col_bad_exec1(new_def_type_col):
    """
    No DS key in kwargs.
    """
    with pytest.raises(ValueError):
        new_def_type_col.exec(floobie='woobie', scooby='doo')


def test_default_type_col_bad_exec2(new_def_type_col):
    """
    DS key value is not a DataSet.
    """
    kwargs = {aent.DS: 'Not a DataSet!'}
    with pytest.raises(TypeError):
        new_def_type_col.exec(**kwargs)


def test_name_ti_exec(new_name_ti):
    assert isinstance(new_name_ti.exec(**GOOD_DS_KWARGS), aent.DataSet)


def test_name_ti_bad_exec1(new_name_ti):
    with pytest.raises(ValueError):
        new_name_ti.exec(floobie='woobie', scooby='doo')


def test_name_ti_bad_exec2(new_name_ti):
    kwargs = {aent.DS: 'Not a DataSet!'}
    with pytest.raises(TypeError):
        new_name_ti.exec(**kwargs)


def test_col_spec_init():
    assert isinstance(aent.ColSpec(TEST_NAME,
                                   {aent.NAME: aent.NameTI('name', aent.TEST_COL_NM)}),
                      aent.ColSpec)


def test_col_spec_exec(new_col_spec):
    assert isinstance(new_col_spec.exec(**GOOD_DS_KWARGS), aent.DataSet)


def test_col_spec_bad_exec1(new_col_spec):
    with pytest.raises(ValueError):
        new_col_spec.exec(floobie='woobie', scooby='doo')


def test_col_spec_bad_exec2(new_col_spec):
    kwargs = {aent.DS: 'Not a DataSet!'}
    with pytest.raises(TypeError):
        new_col_spec.exec(**kwargs)


def test_col_spec_bad_init_no_name():
    with pytest.raises(ValueError):
        aent.ColSpec(TEST_NAME, {'bad': 'components'})


def test_col_spec_bad_init_invalid_instr():
    with pytest.raises(ValueError):
        aent.ColSpec(TEST_NAME, {aent.NAME: aent.NameTI('name', 'new_name'),
                                 'foobar': aent.ColTI('col TI', 'What to do.')})


def test_row_cond_init():
    assert isinstance(aent.RowCond(TEST_NAME, 'x < 5'), aent.RowCond)


def test_row_cond_bad_init():
    with pytest.raises(ValueError):
        aent.RowCond(TEST_NAME, 'Nathan is boss!')


def test_row_cond_bad_kwargs():
    row_cond = aent.RowCond(TEST_NAME, 'x < 5')
    with pytest.raises(ValueError):
        row_cond.exec(floobie='woobie', scooby='doo')


def test_row_spec_init():
    """
    The list passed must consist of RowConds.
    """
    row_spec = aent.RowSpec(TEST_NAME, [aent.RowCond(TEST_NAME, 'x < 5')])
    assert isinstance(row_spec, aent.RowSpec)


def test_row_spec_bad_init():
    """
    The list passed must consist of RowConds.
    """
    with pytest.raises(TypeError):
        aent.RowSpec('RowSpec', [7, 8, 9])


def test_miss_data_init():
    """
    We must construct this with a valid filter.
    """
    assert isinstance(aent.MissingData(aent.STRIP_NAN), aent.MissingData)


def test_miss_data_bad_init():
    """
    We must construct this with a valid filter.
    """
    with pytest.raises(ValueError):
        aent.MissingData('Not a filter')


def test_miss_data_exec(new_missing_data):
    assert isinstance(new_missing_data.exec(**GOOD_DS_KWARGS), aent.DataSet)


def test_miss_data_exec_bad_kwargs(new_missing_data):
    with pytest.raises(ValueError):
        new_missing_data.exec(floobie='woobie', scooby='doo')


def test_orient_init():
    assert isinstance(aent.Orient('Orient', aent.DEF_ORIENT), aent.Orient)


def test_orient_bad_init():
    with pytest.raises(ValueError):
        aent.Orient('Orient', 'Not a valid orientation!')


def test_sort_init():
    assert isinstance(aent.Sort('sort', aent.ASC), aent.Sort)


def test_sort_bad_init():
    with pytest.raises(ValueError):
        aent.Sort('sort', 'Not a valid sort!')


def test_sort_exec(new_sort):
     new_ds = new_sort.exec(**GOOD_DS_KWARGS)
     assert isinstance(new_ds, aent.DataSet)
     assert new_ds.is_sorted(TEST_SORT_ORDER)


def test_sort_exec_bad_kwargs(new_sort):
    with pytest.raises(ValueError):
        new_sort.exec(floobie='woobie', scooby='doo')


def test_title_exec():
    title = aent.Title('Title', TEST_TITLE)
    new_ds = title.exec(**GOOD_DS_KWARGS)
    assert isinstance(new_ds, aent.DataSet)
    assert new_ds.get_title() == TEST_TITLE


def test_title_exec_bad_kwargs():
    title = aent.Title('Title', TEST_TITLE)
    with pytest.raises(ValueError):
        title.exec(floobie='woobie', scooby='doo')


def test_start_init():
    assert isinstance(aent.Start('Start', '01/01/2020'), aent.Start)


def test_start_bad_init():
    with pytest.raises(ValueError):
        aent.Start('Start', '66/66/2020')


def test_origin_init():
    assert isinstance(aent.Origin('Origin', '01/01/2020'), aent.Origin)


def test_origin_bad_init():
    with pytest.raises(ValueError):
        aent.Start('Origin', '66/66/2020')


def test_freq_init():
    """
    We COULD test against all valid freqs here... but I think better
    that is tested elsewhere.
    """
    assert isinstance(aent.Freq('Freq', aent.VALID_FREQ), aent.Freq)


def test_freq_bad_init():
    with pytest.raises(ValueError):
        aent.Freq('Freq', 'Not a valid freq!')


def test_start_exec(new_start):
    assert isinstance(new_start.exec(**GOOD_DS_KWARGS), aent.DataSet)


def test_start_exec_bad_kwargs(new_start):
    with pytest.raises(ValueError):
        new_start.exec(floobie='woobie', scooby='doo')


def test_func_init():
    """
    We get a random valid func so we test various args.
    """
    func = aent.sample_func()
    assert isinstance(aent.AQLFunc('func', func), aent.AQLFunc)


def test_func_bad_init():
    with pytest.raises(ValueError):
        aent.AQLFunc('func', 'Not a good func value!')


def test_close_init():
    """
    We get a random valid close so we test various args.
    """
    close = aent.sample_valid_close()
    assert isinstance(aent.Close('close', close), aent.Close)


def test_close_bad_init():
    with pytest.raises(ValueError):
        aent.Close('close', 'Not a good close value!')


def test_coltype_init():
    col_type = aent.sample_col_type()
    assert isinstance(aent.TypeColTI('col_type', col_type),
                      aent.TypeColTI)


def test_coltype_bad_init():
    with pytest.raises(ValueError):
        aent.TypeColTI('col_type', 'Not a good col type!')


@pytest.mark.skip('Problems with RowJoin given DataSet refactor.')
def test_row_join_exec():
    rj = aent.RowJoin('RowJoin', [aent.AQLObject(aent.TEST_DS1_NM)])
    assert isinstance(rj.exec(**GOOD_DS_KWARGS), aent.DataSet)
