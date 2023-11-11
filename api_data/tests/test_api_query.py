"""
This file tests our API database code.
"""
import random
from unittest.mock import patch
import pytest

import data.freq as frq

import api_data.api_query as aqry


GARBAGE_API_ID = 'an api id we would never use'
GARBAGE_API_NM = 'You dont have to be a prostitute, Jemaine!'
VERY_BIG_NUM = 10000000000


@patch('api_data.cat_query.cat_exists', return_value=True)
def create_test_api(mock_cat_exists) -> str:
    """
    Inserts an API into our database. Returns the API's id.
    """
    ret = aqry.create_api(aqry.TEST_API_FLDS)
    # If we try to insert an API that already exists while testing,
    # that is definitly an error that should break the test.
    if ret == aqry.API_EXISTS:
        raise ValueError(f"An API with id (id={TEST_API_ID}) already exists!")
    return aqry.TEST_API_ID


def gen_api_id():
    return str(random.randint(0, VERY_BIG_NUM) + VERY_BIG_NUM)


@pytest.fixture(scope='function')
def api():
    """
    Creates an active API for the tests. Deletes it after the test is finished.
    """
    aqry.del_api(aqry.TEST_API_ID)
    create_test_api()
    yield
    aqry.del_api(aqry.TEST_API_ID)


@patch('api_data.cat_query.cat_exists', return_value=True)
def test_create_api(mock_cat_exists):
    """
    Test creating an API with everything OK.
    """
    api_id = gen_api_id()
    aqry.create_api({aqry.API_ID: api_id,
                     aqry.STYPE: frq.DAILY,
                     aqry.CAT_CODE: 'AGoodCat'})
    assert aqry.api_exists(api_id)


def test_create_api_bad_cat():
    """
    Test creating an API with a bad cat code.
    """
    with pytest.raises(ValueError):
        aqry.create_api({aqry.API_ID: gen_api_id(),
                         aqry.STYPE: frq.DAILY,
                         aqry.CAT_CODE: "Garbage Cat!!!!"})


def test_create_api_bad_cat2():
    """
    Test creating an API with a bad secondary cat code.
    """
    with pytest.raises(ValueError):
        aqry.create_api({aqry.API_ID: gen_api_id(),
                         aqry.STYPE: frq.DAILY,
                         aqry.CAT_CODE: aqry.A_KNOWN_CAT_CODE,
                         aqry.CAT_CODE2: "Garbage Cat!!!!"})


@patch('api_data.cat_query.cat_exists', return_value=True)
def test_create_api_dup_cat2(mock_cat_exists):
    """
    Test creating an API with a 2nd cat code the same as the 1st.
    """
    with pytest.raises(ValueError):
        aqry.create_api({aqry.API_ID: gen_api_id(),
                         aqry.STYPE: frq.DAILY,
                         aqry.CAT_CODE: aqry.A_KNOWN_CAT_CODE,
                         aqry.CAT_CODE2: aqry.A_KNOWN_CAT_CODE})


def test_api_exists(api):
    """
    Test whether we can tell that an API exists.
    """
    assert aqry.api_exists(aqry.TEST_API_ID)


def test_api_not_exists(api):
    """
    Test whether we can tell that an API does not exist.
    """
    assert not aqry.api_exists(GARBAGE_API_ID)


def test_del_api():
    """
    Test whether we can delete an API.
    """
    create_test_api()
    assert aqry.api_exists(aqry.TEST_API_ID)
    aqry.del_api(aqry.TEST_API_ID)
    assert not aqry.api_exists(aqry.TEST_API_ID)


def test_fetch_API_IDs(api):
    api_ids = aqry.fetch_API_IDs()
    assert isinstance(api_ids, list)
    assert len(api_ids) > 0


def test_fetch_list(api):
    """
    We assume the API db must have at least one API!
    """
    api_list = aqry.fetch_list()
    assert(isinstance(api_list, list))
    assert(len(api_list) > 0)


def test_fetch_dict(api):
    """
    We assume the API db must have at least one API!
    """
    api_dict = aqry.fetch_dict()
    assert(isinstance(api_dict, dict))
    assert(len(api_dict) > 0)


def test_fetch_list_by_subset(api):
    """
    We will use a known API subset here.

    TODO: create API that does not belong to this subset
    """
    api_list = aqry.fetch_list(subset_nm=aqry.TEST_SUBSET)
    assert(isinstance(api_list, list))
    assert len(api_list) > 0
    for doc in api_list:
        # every api fetched should be of this cat:
        assert(doc[aqry.API_SUBSET][aqry.TEST_SUBSET] == 1)


def test_fetch_dict_by_subset(api):
    """
    Test that we can return a subset of APIs as a dict.
    """
    api_dict = aqry.fetch_dict(subset_nm=aqry.TEST_SUBSET)
    assert(isinstance(api_dict, dict))
    assert len(api_dict) > 0
