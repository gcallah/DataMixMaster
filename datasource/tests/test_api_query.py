from copy import deepcopy

import pytest

from unittest.mock import patch

from common.api_consts import CREATOR, CAT_CODE
from common.constants import SUCCESS

import api_data.api_query as aqry

import datasource.api_query as aqry
import datasource.data_source as dsrc
import datasource.sources.fred_source as fsrc
import datasource.sources.wbank_source as wsrc
import datasource.sources.ncei_source as nsrc


BAD_ID = 'We should never get this as an ID!'
BAD_CREATOR = 'This is a rubbish creator!'

TEST_DS_REPO = aqry.load_repos()
TEST_DSRC = dsrc.get_good_dsrc_json()
TEST_DSRC[CAT_CODE] = 'ANY_CODE'
TEST_CAT_CODE = 'ANY_CODE'
TEST_API_ID = dsrc.TEST_API_ID
BAD_API_ID = 'Surely this is not an API id'
SUBSET_NOT_IN_REPO = 'Not a real subset!'


@pytest.fixture(scope='function')
def no_repos():
    aqry.data_srcs = None


@patch('datasource.data_source.DataSource._validate_flds', return_value=None)
def insert_dsrc(repo, a_dsrc, mock_validate):
    repo.insert(a_dsrc)


@pytest.fixture(scope='function')
def new_repo_w_one_dsrc():
    this_repo = deepcopy(TEST_DS_REPO)
    aqry.set_dsrc_repo(this_repo)
    # print(f'{this_repo=}')
    insert_dsrc(this_repo, TEST_DSRC)
    yield this_repo
    this_repo.clear()


@pytest.fixture(scope='function')
def new_repo_w_no_dsrc():
    this_repo = deepcopy(TEST_DS_REPO)
    aqry.set_dsrc_repo(this_repo)
    this_repo.clear()
    yield this_repo
    this_repo.clear()


@patch('api_data.cat_query.exists', return_value=True)
@patch('datasource.data_source.DataSource._validate_flds', return_value=None)
def create_api(mock_exists, mock_validate):
    return aqry.add(TEST_DSRC)


@pytest.fixture(scope='function')
def temp_api():
    """
    Make sure this API is in DB.
    """
    try:
        aqry.delete(TEST_API_ID)
    except ValueError:
        print('API was not there.')
    yield create_api()
    aqry.delete(TEST_API_ID)


def test_repos_are_loaded(new_repo_w_one_dsrc):
    assert aqry.repos_are_loaded()


def test_repos_arent_loaded(no_repos):
    assert not aqry.repos_are_loaded()


@patch('api_data.cat_query.exists', return_value=True)
def test_get_ds_freq(mock_exists, new_repo_w_one_dsrc):
    ret = aqry.get_ds_freq(TEST_API_ID)
    assert ret is not None


def test_get_ds_freq_bad_api(new_repo_w_one_dsrc):
    ret = aqry.get_ds_freq(BAD_API_ID)
    assert ret is None


@patch('api_data.cat_query.exists', return_value=True)
@patch('datasource.data_source.DataSource._validate_flds', return_value=None)
def test_dsrc_factory(mock_exists, mock_validate):
    ds = aqry.dsrc_factory(TEST_DSRC)
    assert isinstance(ds, dsrc.DataSource)


def test_dsrc_factory_bad_creator():
    bad_dsrc = TEST_DSRC.copy()
    bad_dsrc[CREATOR] = BAD_CREATOR
    with pytest.raises(KeyError):
        bds = aqry.dsrc_factory(bad_dsrc)


@patch('api_data.cat_query.exists', return_value=True)
@patch('datasource.data_source.DataSource._validate_flds', return_value=None)
def test_dsrc_factory_fred(mock_exists, mock_validate):
    fs = aqry.dsrc_factory(fsrc.GOOD_FRED_JSON)
    assert isinstance(fs, fsrc.FredSource)


@patch('api_data.cat_query.exists', return_value=True)
def test_dsrc_factory_bad_fred(mock_exists):
    with pytest.raises(KeyError):
        bds = aqry.dsrc_factory(fsrc.BAD_FRED_JSON)


@patch('geo_data.country_query.exists', return_value=True)
@patch('datasource.data_source.DataSource._validate_flds', return_value=None)
def test_dsrc_factory_wbank(mock_country_exists, mock_validate):
    ws = aqry.dsrc_factory(wsrc.good_wsrc_json)
    assert isinstance(ws, wsrc.WBankSource)


def test_dsrc_factory_bad_wbank():
    with pytest.raises(KeyError):
        bds = aqry.dsrc_factory(wsrc.bad_wsrc_json)


@patch('datasource.data_source.DataSource._validate_flds', return_value=None)
def test_dsrc_factory_ncei(mock_validate):
    good_json = nsrc.get_good_json()
    print(f'{good_json=}')
    ns = aqry.dsrc_factory(good_json)
    assert isinstance(ns, nsrc.NceiSource)


@patch('api_data.cat_query.exists', return_value=True)
def test_dsrc_factory_bad_ncei(mock_exists):
    with pytest.raises(ValueError):
        bds = aqry.dsrc_factory(nsrc.bad_ncei_json)


def test_ds_get_data_source(temp_api):
    ret = aqry.get_data_source(TEST_API_ID)
    assert isinstance(ret, dict)


@patch('geo_data.country_query.exists', return_value=True,
       autospec=True)
@patch('datasource.api_query.fetch_API', return_value=TEST_DSRC,
       autospec=True)
@patch('datasource.data_source.DataSource._validate_flds', return_value=None)
def test_ds_load_one(mock_country_exists, mock_fetch,
                     mock_validate, new_repo_w_no_dsrc):
    created = new_repo_w_no_dsrc.load_one(TEST_API_ID)
    assert isinstance(created, dsrc.DataSource)


def test_ds_get_good_json(temp_api):
    ret = aqry.get_data_source_json(TEST_API_ID)
    assert isinstance(ret, dict)


def test_good_ds_insert(new_repo_w_one_dsrc):
    assert TEST_API_ID in new_repo_w_one_dsrc


def test_bad_ds_insert():
    with pytest.raises(TypeError):
        # anything inserted besides a DataSource should fail!
        TEST_DS_REPO.insert(7)


@patch('datasource.data_source.DataSource._validate_flds', return_value=None)
def test_ds_clear(mock_validate):
    TEST_DS_REPO.insert(TEST_DSRC)
    TEST_DS_REPO.clear()
    assert len(TEST_DS_REPO) == 0


def test_ds_contains(new_repo_w_one_dsrc):
    assert TEST_DSRC[dsrc.API_ID] in new_repo_w_one_dsrc


def test_ds_doesnt_contain(new_repo_w_one_dsrc):
    assert BAD_ID not in TEST_DS_REPO


def test_ds_fetch_by_code(new_repo_w_one_dsrc):
    ret = new_repo_w_one_dsrc.fetch_by_code(TEST_DSRC[dsrc.API_ID])
    assert isinstance(ret, dsrc.DataSource)


def test_ds_get_bad_doc():
    assert TEST_DS_REPO.fetch_by_code(BAD_ID) is None


def test_ds_remove(new_repo_w_one_dsrc):
    new_repo_w_one_dsrc.remove(TEST_DSRC[dsrc.API_ID])
    assert TEST_DSRC[dsrc.API_ID] not in new_repo_w_one_dsrc
