"""
This file tests our data source query code.
"""
import random
from unittest.mock import patch
import pytest

import data.freq as frq

import ETL.dsrc_query as dqry


GARBAGE_DSRC_ID = 'an api id we would never use'
GARBAGE_DSRC_NM = 'You dont have to be a prostitute, Jemaine!'
VERY_BIG_NUM = 10000000000


@patch('api_data.cat_query.cat_exists', return_value=True)
def create_test_dsrc(mock_cat_exists) -> str:
    """
    Inserts an data source into our database. Returns the dsrc's id.
    """
    ret = dqry.create_dsrc(dqry.TEST_DSRC_FLDS)
    # If we try to insert an DSRC that already exists while testing,
    # that is definitly an error that should break the test.
    if ret == dqry.DSRC_EXISTS:
        raise ValueError(f"An data source with id (id={TEST_DSRC_ID}) already exists!")
    return dqry.TEST_DSRC_ID


def gen_dsrc_id():
    return str(random.randint(0, VERY_BIG_NUM) + VERY_BIG_NUM)


@pytest.fixture(scope='function')
def dsrc():
    """
    Creates an active data source for the tests. Deletes it after the test is finished.
    """
    dqry.del_dsrc(dqry.TEST_DSRC_ID)
    create_test_dsrc()
    yield
    dqry.del_dsrc(dqry.TEST_DSRC_ID)


@patch('api_data.cat_query.cat_exists', return_value=True)
def test_create_dsrc(mock_cat_exists):
    """
    Test creating an data source with everything OK.
    """
    dsrc_id = gen_dsrc_id()
    dqry.create_dsrc({dqry.DSRC_ID: dsrc_id,
                     dqry.FREQ: frq.DAILY,
                     dqry.CAT_CODE: 'AGoodCat'})
    assert dqry.dsrc_exists(dsrc_id)


def test_create_dsrc_bad_cat():
    """
    Test creating an data source with a bad cat code.
    """
    with pytest.raises(ValueError):
        dqry.create_dsrc({dqry.DSRC_ID: gen_dsrc_id(),
                         dqry.FREQ: frq.DAILY,
                         dqry.CAT_CODE: "Garbage Cat!!!!"})


def test_create_dsrc_bad_cat2():
    """
    Test creating an data source with a bad secondary cat code.
    """
    with pytest.raises(ValueError):
        dqry.create_dsrc({dqry.DSRC_ID: gen_dsrc_id(),
                         dqry.FREQ: frq.DAILY,
                         dqry.CAT_CODE: dqry.A_KNOWN_CAT_CODE,
                         dqry.CAT_CODE2: "Garbage Cat!!!!"})


@patch('api_data.cat_query.cat_exists', return_value=True)
def test_create_dsrc_dup_cat2(mock_cat_exists):
    """
    Test creating an data source with a 2nd cat code the same as the 1st.
    """
    with pytest.raises(ValueError):
        dqry.create_dsrc({dqry.DSRC_ID: gen_dsrc_id(),
                         dqry.FREQ: frq.DAILY,
                         dqry.CAT_CODE: dqry.A_KNOWN_CAT_CODE,
                         dqry.CAT_CODE2: dqry.A_KNOWN_CAT_CODE})


def test_dsrc_exists(dsrc):
    """
    Test whether we can tell that an data source exists.
    """
    assert dqry.dsrc_exists(dqry.TEST_DSRC_ID)


def test_dsrc_not_exists(dsrc):
    """
    Test whether we can tell that an data source does not exist.
    """
    assert not dqry.dsrc_exists(GARBAGE_DSRC_ID)


def test_del_dsrc():
    """
    Test whether we can delete an data source.
    """
    create_test_dsrc()
    assert dqry.dsrc_exists(dqry.TEST_DSRC_ID)
    dqry.del_dsrc(dqry.TEST_DSRC_ID)
    assert not dqry.dsrc_exists(dqry.TEST_DSRC_ID)


def test_fetch_list(dsrc):
    """
    We assume the data source db must have at least one data source!
    """
    dsrc_list = dqry.fetch_list()
    assert(isinstance(dsrc_list, list))
    assert(len(dsrc_list) > 0)


def test_fetch_dict(dsrc):
    """
    We assume the data source db must have at least one data source!
    """
    dsrc_dict = dqry.fetch_dict()
    assert(isinstance(dsrc_dict, dict))
    assert(len(dsrc_dict) > 0)


def test_fetch_list_by_subset(dsrc):
    """
    We will use a known data source subset here.

    TODO: create data source that does not belong to this subset
    """
    dsrc_list = dqry.fetch_list(subset=dqry.TEST_SUBSET)
    assert(isinstance(dsrc_list, list))
    assert len(dsrc_list) > 0
    for doc in dsrc_list:
        # every api fetched should be of this cat:
        assert(doc[dqry.SUBSET][dqry.TEST_SUBSET] == 1)


def test_fetch_dict_by_subset(dsrc):
    """
    Test that we can return a subset of data sources as a dict.
    """
    dsrc_dict = dqry.fetch_dict(subset=dqry.TEST_SUBSET)
    assert(isinstance(dsrc_dict, dict))
    assert len(dsrc_dict) > 0
