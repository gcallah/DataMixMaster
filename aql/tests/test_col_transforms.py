import pytest

import data.freq as frq
import report.data_set as ds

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


@pytest.fixture(scope='function')
def valid_specs():
    return [{ctrn.NAME: 'a', ctrn.RENAME: 'b'},
            {ctrn.NAME: 'c', ctrn.RENAME: 'd'}]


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


"""
Test the col TI parse functions.
"""
TEST_FORMAT = '%f'


def test_parse_rename():
    assert isinstance(ctrn.parse_rename('New name'), ctrn.RenameColTI)


def test_parse_format():
    assert isinstance(ctrn.parse_format(TEST_FORMAT), ctrn.FormatColTI)


def test_parse_type():
    good_type = ctrn.sample_col_type()
    assert isinstance(ctrn.parse_type(good_type), ctrn.TypeColTI)


def test_parse_name():
    assert isinstance(ctrn.parse_name("Any string should do."),
                      ctrn.NameTI)


def test_parse_label():
    assert isinstance(ctrn.parse_label('LABEL'), aent.AQLField)


def test_parse_closed():
    close = aent.sample_valid_close()
    assert isinstance(ctrn.parse_closed(close), ctrn.Close)


def test_parse_func():
    func = ctrn.sample_func()
    assert isinstance(ctrn.parse_func(func), ctrn.AQLFunc)


def test_parse_resample_ti():
    """
    Make sure this returns a function.
    """
    func = ctrn.sample_func()
    resample_ti = ctrn.parse_resample_ti(ctrn.VALID_RESAMPLE_FUNC, func)
    assert resample_ti.is_callable()


def test_parse_resamples():
    resamples = {ctrn.LABEL: 'Some label'}
    assert isinstance(ctrn.parse_resamples(resamples),
                      ctrn.ResampleColTI)


def test_parse_resamples_no_resamples():
    with pytest.raises(ValueError):
        ctrn.parse_resamples(None)


def test_func_init():
    """
    We get a random valid func so we test various args.
    """
    func = aent.sample_func()
    assert isinstance(ctrn.AQLFunc('func', func), ctrn.AQLFunc)


def test_func_bad_init():
    with pytest.raises(ValueError):
        ctrn.AQLFunc('func', 'Not a good func value!')


def test_close_init():
    """
    We get a random valid close so we test various args.
    """
    close = aent.sample_valid_close()
    assert isinstance(ctrn.Close('close', close), ctrn.Close)


def test_close_bad_init():
    with pytest.raises(ValueError):
        ctrn.Close('close', 'Not a good close value!')


def test_parse_col_TIs():
    valid_dict = {ctrn.NAME: 'a', ctrn.RENAME: 'b'}
    assert isinstance(ctrn.parse_col_TIs(valid_dict), ctrn.ColSpec)


def test_parse_col_specs(valid_specs):
    assert isinstance(ctrn.parse_col_specs(valid_specs), ctrn.ColSpecs)


def test_parse_col_specs_len(valid_specs):
    assert len(ctrn.parse_col_specs(valid_specs)) == len(valid_specs)


def test_resample_ti_exec():
    """
    Does a column's `resample:` instruction actually resample? Monthly
    totals for one quarter should sum to a single quarterly value.
    """
    monthly = ds.make_test_dset(['total'], [[1.0], [2.0], [4.0]],
                                freq=frq.MONTHLY, start_date='2021-01-01')
    resample_ti = ctrn.parse_resamples({ctrn.FUNC: 'sum'})
    qtrly = resample_ti.exec(**{aent.DS: monthly, aent.FREQ: frq.QUARTERLY})
    assert list(qtrly.get_data().pd_df['total']) == [7.0]
