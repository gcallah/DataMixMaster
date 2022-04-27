import pytest
import json

from datasource.stype import DAILY
import datasource.data_source as dsrc

GOOD_COL_NM = 'a good name'
GOOD_COL_RENM = 'another good one'

GOOD_SOURCE_COL = dsrc.SourceCol(GOOD_COL_NM,
                                 rename=GOOD_COL_RENM,
                                 drop=False,
                                 domain=dsrc.DOM_DEFAULT)

GOOD_COL_JSON = {dsrc.DROP: False,
                 dsrc.RENAME: GOOD_COL_RENM,
                 dsrc.DOMAIN: dsrc.DOM_DEFAULT}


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
    with pytest.raises(Exception):
        source_col = dsrc.SourceCol(3.14)


def test_bad_renm_source_col_init():
    with pytest.raises(Exception):
        source_col = dsrc.SourceCol('good', rename=3.14)


def test_bad_dom_source_col_init():
    with pytest.raises(Exception):
        source_col = dsrc.SourceCol('good', domain='a rubbish domain!!!')


def test_bad_drop_source_col_init():
    with pytest.raises(Exception):
        # we can't both drop and rename a column!
        source_col = dsrc.SourceCol('good', drop=True, rename='No!')


def test_source_col_json():
    """
    If to_json() fails, dumps() will raise an exception.
    """
    json_str = json.dumps(GOOD_SOURCE_COL.to_json())
    assert(isinstance(json_str, str))


GOOD_COL_DICT = {'col1': {dsrc.RENAME: 'col1A',
                          dsrc.DROP: False,
                          dsrc.DOMAIN: dsrc.DOM_DEFAULT},
                 'col2': {dsrc.RENAME: None,
                          dsrc.DROP: True}}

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


# Here's the init for a DataSource for handy reference:
#    def __init__(self, name, cat_code, stype, dtype=TIME_SERIES,
#                 cols=None, **kwargs):

GOOD_DSRC_JSON = {dsrc.NAME: 'hello world',
                  dsrc.CAT_CODE: dsrc.A_KNOWN_CAT_CODE,
                  dsrc.STYPE: dsrc.DAILY,
                  dsrc.COLS: GOOD_COL_DICT}


def test_dsrc_from_json():
    # do a copy cause from_json() deletes dict fields.
    good_dsrc_copy = GOOD_DSRC_JSON.copy()
    new_ds = dsrc.DataSource.from_json(good_dsrc_copy)
    assert isinstance(new_ds, dsrc.DataSource)


ADDED_FLD = 'added_fld'


def test_dsrc_from_json_w_added_flds():
    # do a copy cause from_json() deletes dict fields.
    good_dsrc_copy = GOOD_DSRC_JSON.copy()
    good_dsrc_copy[ADDED_FLD] = 'Added value!'
    new_ds = dsrc.DataSource.from_json(good_dsrc_copy)
    assert isinstance(new_ds, dsrc.DataSource)
    new_ds_json = new_ds.to_json()
    assert ADDED_FLD in new_ds_json


def test_dsrc_from_bad__json():
    bad_dsrc_json = GOOD_DSRC_JSON.copy()
    bad_dsrc_json[dsrc.STYPE] = 'bad stype!'
    with pytest.raises(ValueError):
        new_ds = dsrc.DataSource.from_json(bad_dsrc_json)


def test_bad_dtype():
    with pytest.raises(ValueError):
        new_ds = dsrc.DataSource("hello world",
                                 dsrc.A_KNOWN_CAT_CODE,
                                 dsrc.DAILY,
                                 dtype="Garbage!")


def test_good_dsrc_init():
    new_ds = dsrc.DataSource('A fine name',
                             dsrc.A_KNOWN_CAT_CODE,
                             dsrc.DAILY,
                             cols=GOOD_COL_DICT)
    assert isinstance(new_ds, dsrc.DataSource)


def test_bad_dsrc_nm_init():
    with pytest.raises(Exception):
        new_ds = dsrc.DataSource(3.14,
                                 dsrc.A_KNOWN_CAT_CODE,
                                 dsrc.DAILY)


def test_bad_dsrc_cat_init():
    with pytest.raises(Exception):
        new_ds = dsrc.DataSource('A fine name',
                                 'But a BAAAD cat code!',
                                 dsrc.DAILY)


def test_bad_dsrc_stype_init():
    with pytest.raises(Exception):
        new_ds = dsrc.DataSource('A fine name',
                                 dsrc.A_KNOWN_CAT_CODE,
                                 'But a bad stype!')


def test_bad_dsrc_cols_init():
    with pytest.raises(Exception):
        new_ds = dsrc.DataSource('A fine name',
                                 dsrc.A_KNOWN_CAT_CODE,
                                 dsrc.DAILY,
                                 cols='Bad col set!')


def test_dsrc_to_json():
    """
    If to_json() fails, dumps() will raise an exception.
    """
    new_ds = dsrc.DataSource('A fine name',
                             dsrc.A_KNOWN_CAT_CODE,
                             dsrc.DAILY,
                             cols=GOOD_COL_DICT)
    json_str = json.dumps(new_ds.to_json())
    assert(isinstance(json_str, str))
