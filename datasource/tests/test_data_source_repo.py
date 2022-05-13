import pytest

import datasource.data_source_repo as dsrc_repo
import datasource.data_source as dsrc
import datasource.fred_source as fsrc
import datasource.wbank_source as wsrc
import datasource.ncei_source as nsrc


BAD_ID = 'We should never get this as an ID!'
BAD_CREATOR = 'This is a rubbish creator!'

TEST_DS_REPO = dsrc_repo.DataSources()
# These get random huge IDs so they should be different!
TEST_DSRC = dsrc.GOOD_DSRC_JSON
TEST_DSRC2 = dsrc.GOOD_DSRC_JSON


def test_dsrc_factory():
    ds = dsrc_repo.dsrc_factory(TEST_DSRC)
    assert isinstance(ds, dsrc.DataSource)


def test_dsrc_factory_bad_creator():
    bad_dsrc = TEST_DSRC.copy()
    bad_dsrc[dsrc.CREATOR] = BAD_CREATOR
    with pytest.raises(KeyError):
        bds = dsrc_repo.dsrc_factory(bad_dsrc)


def test_dsrc_factory_fred():
    fs = dsrc_repo.dsrc_factory(fsrc.GOOD_FRED_JSON)
    assert isinstance(fs, fsrc.FredSource)


def test_dsrc_factory_bad_fred():
    with pytest.raises(KeyError):
        bds = dsrc_repo.dsrc_factory(fsrc.BAD_FRED_JSON)


def test_dsrc_factory_wbank():
    ws = dsrc_repo.dsrc_factory(wsrc.good_wsrc_json)
    assert isinstance(ws, wsrc.WBankSource)


def test_dsrc_factory_bad_wbank():
    with pytest.raises(KeyError):
        bds = dsrc_repo.dsrc_factory(wsrc.bad_wsrc_json)


def test_dsrc_factory_ncei():
    ns = dsrc_repo.dsrc_factory(nsrc.good_ncei_json)
    assert isinstance(ns, nsrc.NceiSource)


def test_dsrc_factory_bad_ncei():
    with pytest.raises(KeyError):
        bds = dsrc_repo.dsrc_factory(nsrc.bad_ncei_json)


def test_good_ds_insert():
    TEST_DS_REPO.insert(TEST_DSRC)
    TEST_DS_REPO.insert(TEST_DSRC2)
    assert TEST_DSRC[dsrc.API_ID] in TEST_DS_REPO
    TEST_DS_REPO.clear()


def test_bad_ds_insert():
    with pytest.raises(TypeError):
        # anything inserted besides a DataSource should fail!
        TEST_DS_REPO.insert(7)


def test_ds_clear():
    TEST_DS_REPO.insert(TEST_DSRC)
    TEST_DS_REPO.clear()
    assert len(TEST_DS_REPO) == 0


def test_ds_contains():
    TEST_DS_REPO.insert(TEST_DSRC)
    assert TEST_DSRC[dsrc.API_ID] in TEST_DS_REPO
    TEST_DS_REPO.clear()


def test_ds_doesnt_contain():
    assert BAD_ID not in TEST_DS_REPO


def test_ds_good_get_json():
    TEST_DS_REPO.insert(TEST_DSRC)
    ret = dsrc_repo.get_data_source_json(TEST_DSRC[dsrc.API_ID],
                                         TEST_DS_REPO)
    assert isinstance(ret, dict)
    TEST_DS_REPO.clear()


def test_ds_good_get():
    TEST_DS_REPO.insert(TEST_DSRC)
    ret = TEST_DS_REPO.get_doc(TEST_DSRC[dsrc.API_ID])
    assert isinstance(ret, dsrc.DataSource)
    TEST_DS_REPO.clear()


def test_ds_bad_get():
    assert TEST_DS_REPO.get_doc(BAD_ID) is None


def test_ds_remove():
    TEST_DS_REPO.insert(TEST_DSRC)
    TEST_DS_REPO.remove(TEST_DSRC[dsrc.API_ID])
    assert TEST_DSRC[dsrc.API_ID] not in TEST_DS_REPO
