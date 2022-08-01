import pytest

import aql.aql_entities as aent
import aql.col_transforms as ctrn

# when your exec() needs a DataSet:
GOOD_DS_KWARGS = {aent.DS: aent.TEST_DATA_SET,
                  aent.DSS: [aent.TEST_DATA_SET]}


@pytest.fixture(scope='function')
def new_def_col_specs():
    return ctrn.DefaultColSpecs()


@pytest.fixture(scope='function')
def new_def_type_col():
    return ctrn.DefaultTypeCol('Def Type Col')


@pytest.fixture(scope='function')
def new_col_spec():
    return ctrn.ColSpec({aent.NAME: ctrn.NameTI(aent.TEST_COL_NM)})


@pytest.fixture(scope='function')
def new_name_ti():
    return ctrn.NameTI(aent.TEST_COL_NM)


def test_name_ti_exec(new_name_ti):
    assert isinstance(new_name_ti.exec(**GOOD_DS_KWARGS), aent.DataSet)


def test_name_ti_bad_exec1(new_name_ti):
    with pytest.raises(ValueError):
        new_name_ti.exec(floobie='woobie', scooby='doo')


def test_name_ti_bad_exec2(new_name_ti):
    kwargs = {aent.DS: 'Not a DataSet!'}
    with pytest.raises(TypeError):
        new_name_ti.exec(**kwargs)


def test_coltype_init():
    col_type = ctrn.sample_col_type()
    assert isinstance(ctrn.TypeColTI(col_type), ctrn.TypeColTI)


def test_coltype_bad_init():
    with pytest.raises(ValueError):
        ctrn.TypeColTI('Not a good col type!')


def test_col_spec_exec(new_col_spec):
    assert isinstance(new_col_spec.exec(**GOOD_DS_KWARGS), aent.DataSet)


def test_col_spec_bad_exec1(new_col_spec):
    with pytest.raises(ValueError):
        new_col_spec.exec(floobie='woobie', scooby='doo')


def test_col_spec_bad_exec2(new_col_spec):
    kwargs = {aent.DS: 'Not a DataSet!'}
    with pytest.raises(TypeError):
        new_col_spec.exec(**kwargs)


def test_col_spec_init():
    assert isinstance(ctrn.ColSpec({aent.NAME: ctrn.NameTI(aent.TEST_COL_NM)}),
                      ctrn.ColSpec)


def test_col_spec_bad_init_no_name():
    with pytest.raises(ValueError):
        ctrn.ColSpec({'bad': 'components'})


def test_col_spec_bad_init_invalid_instr():
    with pytest.raises(ValueError):
        ctrn.ColSpec({aent.NAME: ctrn.NameTI('new_name'),
                     'foobar': ctrn.ColTI(val='What to do.')})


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
