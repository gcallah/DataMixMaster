from copy import deepcopy

import pytest

from unittest.mock import patch

from common.api_consts import CREATOR, CAT_CODE
from common.constants import SUCCESS

import data.apis as db_api

import datasource.data_repos.data_source_repo as dsrc_repo
import datasource.data_source as dsrc
import datasource.sources.fred_source as fsrc
import datasource.sources.wbank_source as wsrc
import datasource.sources.ncei_source as nsrc


BAD_ID = 'We should never get this as an ID!'
BAD_CREATOR = 'This is a rubbish creator!'

TEST_DS_REPO = dsrc_repo.load_repos()
TEST_DSRC = dsrc.GOOD_DSRC_JSON
TEST_DSRC[CAT_CODE] = 'MICRO'  # 'MACRO'
TEST_CAT_CODE = 'MICRO'  # dsrc.A_KNOWN_CAT_CODE
TEST_API_ID = dsrc.TEST_API_ID
BAD_API_ID = 'Surely this is not an API id'
CAT_CODE_NOT_IN_REPO = 'COMPU'
BAD_CAT_CODE = 'Not a real cat code!'
SUBSET_NOT_IN_REPO = 'Not a real subset!'


@pytest.fixture(scope='function')
def no_repos():
    dsrc_repo.data_srcs = None


@patch('datasource.data_repos.data_repo.cat_exists', return_value=True)
def insert_dsrc(repo, a_dsrc, mock_cat_exists):
    repo.insert(a_dsrc)


@pytest.fixture(scope='function')
def new_repo_w_one_dsrc():
    this_repo = deepcopy(TEST_DS_REPO)
    dsrc_repo.set_dsrc_repo(this_repo)
    # print(f'{this_repo=}')
    insert_dsrc(this_repo, TEST_DSRC)
    yield this_repo
    this_repo.clear()


@pytest.fixture(scope='function')
def new_repo_w_no_dsrc():
    this_repo = deepcopy(TEST_DS_REPO)
    dsrc_repo.set_dsrc_repo(this_repo)
    this_repo.clear()
    yield this_repo
    this_repo.clear()


@patch('data.cats.cat_exists', return_value=True)
def create_api(mock_cat_exists):
    return db_api.create_api(TEST_DSRC)


@pytest.fixture(scope='function')
def temp_api():
    del_ret = db_api.del_api(TEST_API_ID)
    yield create_api()
    if del_ret != SUCCESS:
        # if it wasn't there when we started, remove it:
        db_api.del_api(TEST_API_ID)


def test_repos_are_loaded(new_repo_w_one_dsrc):
    assert dsrc_repo.repos_are_loaded()


def test_repos_arent_loaded(no_repos):
    assert not dsrc_repo.repos_are_loaded()


@patch('datasource.data_repos.data_repo.cat_exists', return_value=True)
def test_get_ds_freq(mock_cat_exists, new_repo_w_one_dsrc):
    ret = dsrc_repo.get_ds_freq(TEST_API_ID)
    assert ret is not None


def test_get_ds_freq_bad_api(new_repo_w_one_dsrc):
    ret = dsrc_repo.get_ds_freq(BAD_API_ID)
    assert ret is None


@patch('datasource.data_repos.data_repo.cat_exists', return_value=True)
def test_dsrc_factory(mock_cat_exists):
    ds = dsrc_repo.dsrc_factory(TEST_DSRC)
    assert isinstance(ds, dsrc.DataSource)


def test_dsrc_factory_bad_creator():
    bad_dsrc = TEST_DSRC.copy()
    bad_dsrc[CREATOR] = BAD_CREATOR
    with pytest.raises(KeyError):
        bds = dsrc_repo.dsrc_factory(bad_dsrc)


@patch('datasource.data_repos.data_repo.cat_exists', return_value=True)
def test_dsrc_factory_fred(mock_cat_exists):
    fs = dsrc_repo.dsrc_factory(fsrc.GOOD_FRED_JSON)
    assert isinstance(fs, fsrc.FredSource)


def test_dsrc_factory_bad_fred():
    with pytest.raises(KeyError):
        bds = dsrc_repo.dsrc_factory(fsrc.BAD_FRED_JSON)


@patch('datasource.data_repos.data_repo.cat_exists', return_value=True)
@patch('datasource.data_repos.country_repo.country_exists', return_value=True)
def test_dsrc_factory_wbank(mock_cat_exists, mock_country_exists):
    ws = dsrc_repo.dsrc_factory(wsrc.good_wsrc_json)
    assert isinstance(ws, wsrc.WBankSource)


def test_dsrc_factory_bad_wbank():
    with pytest.raises(KeyError):
        bds = dsrc_repo.dsrc_factory(wsrc.bad_wsrc_json)


@patch('datasource.data_repos.data_repo.cat_exists', return_value=True)
def test_dsrc_factory_ncei(mock_cat_exists):
    ns = dsrc_repo.dsrc_factory(nsrc.good_ncei_json)
    assert isinstance(ns, nsrc.NceiSource)


@patch('datasource.data_repos.data_repo.cat_exists', return_value=True)
def test_dsrc_factory_bad_ncei(mock_cat_exists):
    with pytest.raises(KeyError):
        bds = dsrc_repo.dsrc_factory(nsrc.bad_ncei_json)


def test_ds_get_data_source(new_repo_w_one_dsrc):
    ret = dsrc_repo.get_data_source(TEST_API_ID)
    assert isinstance(ret, dsrc.DataSource)


@patch('datasource.data_repos.data_repo.cat_exists', return_value=True)
def test_ds_load_one(mock_cat_exists, new_repo_w_no_dsrc, temp_api):
    ret = new_repo_w_no_dsrc.load_one(TEST_API_ID)
    assert ret is not None


def test_ds_find(new_repo_w_one_dsrc):
    ret = new_repo_w_one_dsrc.find(cat_code=TEST_CAT_CODE)
    assert len(ret) > 0


@pytest.mark.skip('Have to figure out how to mock this properly.')
def test_ds_find_cat_code_not_there(new_repo_w_one_dsrc):
    ret = new_repo_w_one_dsrc.find(cat_code=CAT_CODE_NOT_IN_REPO)
    assert len(ret) == 0


def test_ds_find_subset_not_there(new_repo_w_one_dsrc):
    ret = new_repo_w_one_dsrc.find(subset=SUBSET_NOT_IN_REPO)
    assert len(ret) == 0


def test_ds_get_good_json(new_repo_w_one_dsrc):
    ret = dsrc_repo.get_data_source_json(TEST_API_ID)
    assert isinstance(ret, dict)


def test_good_ds_insert(new_repo_w_one_dsrc):
    assert TEST_API_ID in new_repo_w_one_dsrc


def test_bad_ds_insert():
    with pytest.raises(TypeError):
        # anything inserted besides a DataSource should fail!
        TEST_DS_REPO.insert(7)


@patch('datasource.data_repos.data_repo.cat_exists', return_value=True)
def test_ds_clear(mock_cat_exists):
    TEST_DS_REPO.insert(TEST_DSRC)
    TEST_DS_REPO.clear()
    assert len(TEST_DS_REPO) == 0


def test_ds_contains(new_repo_w_one_dsrc):
    assert TEST_DSRC[dsrc.API_ID] in new_repo_w_one_dsrc


def test_ds_doesnt_contain(new_repo_w_one_dsrc):
    assert BAD_ID not in TEST_DS_REPO


def test_ds_get_doc(new_repo_w_one_dsrc):
    ret = new_repo_w_one_dsrc.get_doc(TEST_DSRC[dsrc.API_ID])
    assert isinstance(ret, dsrc.DataSource)


def test_ds_get_bad_doc():
    assert TEST_DS_REPO.get_doc(BAD_ID) is None


def test_ds_remove(new_repo_w_one_dsrc):
    new_repo_w_one_dsrc.remove(TEST_DSRC[dsrc.API_ID])
    assert TEST_DSRC[dsrc.API_ID] not in new_repo_w_one_dsrc
