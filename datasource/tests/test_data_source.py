from unittest.mock import patch
import pytest
import json

from data.freq import DAILY
import datasource.data_source as dsrc
from datasource.data_source import GOOD_DSRC_JSON


BAD_COL_DICT = {'col1': {dsrc.RENAME: 3.14}, 'col2': {dsrc.DOMAIN: 'oooooh'}}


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
