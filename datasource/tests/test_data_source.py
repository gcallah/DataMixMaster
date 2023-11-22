from unittest.mock import patch
import pytest
import json

from data.freq import DAILY
import datasource.data_source as dsrc
from datasource.data_source import GOOD_COL_NM, GOOD_COL_JSON
from datasource.data_source import GOOD_SOURCE_COL, GOOD_COL_DICT
from datasource.data_source import GOOD_DSRC_JSON


def test_good_col_from_json():
    new_col = dsrc.SourceCol.from_json(GOOD_COL_NM, GOOD_COL_JSON)
    assert isinstance(new_col, dsrc.SourceCol)


def test_bad_col_from_json():
    bad_col_json = GOOD_COL_JSON.copy()
    bad_col_json[dsrc.DROP] = 3.14
    with pytest.raises(Exception):
        new_col = dsrc.SourceCol.from_json(GOOD_COL_NM, bad_col_json)


def test_source_col_init():
    assert isinstance(GOOD_SOURCE_COL, dsrc.SourceCol)


def test_bad_nm_source_col_init():
    with pytest.raises(TypeError):
        source_col = dsrc.SourceCol(3.14)


def test_bad_renm_source_col_init():
    with pytest.raises(TypeError):
        source_col = dsrc.SourceCol('good', rename=3.14)


def test_bad_dom_source_col_init():
    with pytest.raises(ValueError):
        source_col = dsrc.SourceCol('good', domain='a rubbish domain!!!')


def test_bad_drop_source_col_init():
    with pytest.raises(ValueError):
        # we can't both drop and rename a column!
        source_col = dsrc.SourceCol('good', drop=True, rename='No!')


def test_source_col_json():
    """
    If to_json() fails, dumps() will raise an exception.
    """
    json_str = json.dumps(GOOD_SOURCE_COL.to_json())
    assert(isinstance(json_str, str))

BAD_COL_DICT = {'col1': {dsrc.RENAME: 3.14}, 'col2': {dsrc.DOMAIN: 'oooooh'}}


def test_source_cols_from_json():
    src_cols = dsrc.SourceColSet.from_json(GOOD_COL_DICT)
    assert isinstance(src_cols, dsrc.SourceColSet)


def test_bad_source_cols_from_json():
    with pytest.raises(Exception):
        src_cols = dsrc.SourceColSet.from_json(BAD_COL_DICT)


def test_source_cols_init():
    src_cols = dsrc.SourceColSet(GOOD_COL_DICT)
    assert isinstance(src_cols, dsrc.SourceColSet)


def test_bad_source_cols_init():
    with pytest.raises(Exception):
        src_cols = dsrc.SourceColSet(BAD_COL_DICT)


def test_source_cols_to_json():
    """
    If to_json() fails, dumps() will raise an exception.
    """
    src_cols = dsrc.SourceColSet(GOOD_COL_DICT)
    json_str = json.dumps(src_cols.to_json())


@patch('api_data.cat_query.exists', return_value=True)
def test_ds_get_data(mock_cat_exists):
    new_ds = dsrc.DataSource.from_json(GOOD_DSRC_JSON)


@patch('api_data.cat_query.exists', return_value=True)
def test_dsrc_from_json(mock_cat_exists):
    new_ds = dsrc.DataSource.from_json(GOOD_DSRC_JSON)
    assert isinstance(new_ds, dsrc.DataSource)


ADDED_FLD = 'added_fld'


@patch('api_data.cat_query.exists', return_value=True)
def test_dsrc_from_json_w_added_flds(mock_cat_exists):
    # do a copy cause from_json() deletes dict fields.
    good_dsrc_copy = GOOD_DSRC_JSON.copy()
    good_dsrc_copy[ADDED_FLD] = 'Added value!'
    new_ds = dsrc.DataSource.from_json(good_dsrc_copy)
    assert isinstance(new_ds, dsrc.DataSource)
    new_ds_json = new_ds.to_json()
    assert ADDED_FLD in new_ds_json


def test_dsrc_from_json_bad_stype():
    bad_dsrc_json = GOOD_DSRC_JSON.copy()
    bad_dsrc_json[dsrc.STYPE] = 'bad stype!'
    with pytest.raises(ValueError):
        new_ds = dsrc.DataSource.from_json(bad_dsrc_json)


def test_dsrc_from_json_bad_cat_code():
    bad_dsrc_json = GOOD_DSRC_JSON.copy()
    bad_dsrc_json[dsrc.CAT_CODE] = 'bad cat code!'
    with pytest.raises(ValueError):
        new_ds = dsrc.DataSource.from_json(bad_dsrc_json)


@patch('api_data.cat_query.exists', return_value=True)
def test_dsrc_to_json(mock_cat_exists):
    """
    If to_json() fails, dumps() will raise an exception.
    """
    new_ds = dsrc.DataSource.from_json(GOOD_DSRC_JSON)
    json_str = json.dumps(new_ds.to_json())
    assert(isinstance(json_str, str))


def test_get_data_col():
    """
    Verifies that we are properly creating the cols field
    """
    ret = dsrc.get_data_col(cols_to_omit=dsrc.TEST_COLS_TO_OMIT,
                       col_to_include=dsrc.TEST_COL_TO_INCLUDE)
    assert ret == dsrc.TEST_DATA_COL_RES
