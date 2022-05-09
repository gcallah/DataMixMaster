import pytest
import json

from datasource.stype import DAILY
import datasource.data_source as dsrc
from datasource.data_source import GOOD_COL_NM, GOOD_COL_JSON
from datasource.data_source import GOOD_SOURCE_COL, GOOD_COL_DICT
from datasource.data_source import GOOD_DSRC_JSON
from datasource.data_source import _bld_url, PARAMS, URL, VAR_PARAMS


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


def test_ds_get_data():
    new_ds = dsrc.DataSource.from_json(GOOD_DSRC_JSON)


def test_dsrc_from_json():
    new_ds = dsrc.DataSource.from_json(GOOD_DSRC_JSON)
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


def test_dsrc_to_json():
    """
    If to_json() fails, dumps() will raise an exception.
    """
    new_ds = dsrc.DataSource.from_json(GOOD_DSRC_JSON)
    json_str = json.dumps(new_ds.to_json())
    assert(isinstance(json_str, str))


def test_bld_url_no_param():
    """
    Test that we can build a url with no parameters.
    """
    api = {
        "url": "https://url.com/data"
    }

    url = _bld_url(api)
    assert url == "https://url.com/data"


def test_bld_url_single_param():
    """
    Test that we can build a url with one parameter.
    """
    api = {
        "url": "https://url.com/data",
        "params":
        {
            "api_key": "Ojg3NWE2OTRj"
        }
    }

    url = _bld_url(api)
    assert url == "https://url.com/data?&api_key=Ojg3NWE2OTRj"


def test_bld_url_multi_param():
    """
    Test that we can build a url with more than one paramter.
    Test is dependent on the order of the parameters: must be rewritten.
    """
    mock_api_2 = {
        "url": "https://url.com/data",
        "params":
            {
                "method": "GetData",
                "DataSetName": "GDPbyIndustry",
                "Year": "2018",
                "Industry": "11",
                "tableID": "ALL",
                "Frequency": "A,Q",
                "ResultFormat": "json",
                "UserID": "51FA2546"
            }
    }
    url = _bld_url(mock_api_2)
    assert url == "https://url.com/data"\
                  "?&method=GetData&DataSetName=GDPbyIndustry"\
                  "&Year=2018&Industry=11"\
                  "&tableID=ALL&Frequency=A,Q&ResultFormat=json"\
                  "&UserID=51FA2546"


def test_bld_url_variable_param():
    """
    Test that we can build a url with variable parameters.
    Test must be rewritten.
    """
    assert True
