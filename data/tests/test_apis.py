"""
This file tests our API database code.
"""
import random
from unittest.mock import patch
import pytest

import data.apis as apis
import data.cat_query as cqry
import data.freq as frq


GARBAGE_API_ID = 'an api id we would never use'
GARBAGE_API_NM = 'You dont have to be a prostitute, Jemaine!'
VERY_BIG_NUM = 10000000000


@patch('data.cat_query.cat_exists', return_value=True)
def create_test_api(mock_cat_exists) -> str:
    """
    Inserts an API into our database. Returns the API's id.
    """
    ret = apis.create_api(apis.TEST_API_FLDS)
    # If we try to insert an API that already exists while testing,
    # that is definitly an error that should break the test.
    if ret == apis.API_EXISTS:
        raise ValueError(f"An API with id (id={TEST_API_ID}) already exists!")
    return apis.TEST_API_ID


def gen_api_id():
    return str(random.randint(0, VERY_BIG_NUM) + VERY_BIG_NUM)


@pytest.fixture(scope='function')
def api():
    """
    Creates an active API for the tests. Deletes it after the test is finished.
    """
    apis.del_api(apis.TEST_API_ID)
    create_test_api()
    yield
    apis.del_api(apis.TEST_API_ID)


@patch('data.cat_query.cat_exists', return_value=True)
def test_create_api(mock_cat_exists):
    """
    Test creating an API with everything OK.
    """
    api_id = gen_api_id()
    apis.create_api({apis.API_ID: api_id,
                     apis.STYPE: frq.DAILY,
                     apis.CAT_CODE: 'AGoodCat'})
    assert apis.api_exists(api_id)


def test_create_api_bad_cat():
    """
    Test creating an API with a bad cat code.
    """
    with pytest.raises(ValueError):
        apis.create_api({apis.API_ID: gen_api_id(),
                         apis.STYPE: frq.DAILY,
                         apis.CAT_CODE: "Garbage Cat!!!!"})


def test_create_api_bad_cat2():
    """
    Test creating an API with a bad secondary cat code.
    """
    with pytest.raises(ValueError):
        apis.create_api({apis.API_ID: gen_api_id(),
                         apis.STYPE: frq.DAILY,
                         apis.CAT_CODE: cqry.A_KNOWN_CAT_CODE,
                         apis.CAT_CODE2: "Garbage Cat!!!!"})


@patch('data.cat_query.cat_exists', return_value=True)
def test_create_api_dup_cat2(mock_cat_exists):
    """
    Test creating an API with a 2nd cat code the same as the 1st.
    """
    with pytest.raises(ValueError):
        apis.create_api({apis.API_ID: gen_api_id(),
                         apis.STYPE: frq.DAILY,
                         apis.CAT_CODE: cqry.A_KNOWN_CAT_CODE,
                         apis.CAT_CODE2: cqry.A_KNOWN_CAT_CODE})


def test_api_exists(api):
    """
    Test whether we can tell that an API exists.
    """
    assert apis.api_exists(apis.TEST_API_ID)


def test_api_not_exists(api):
    """
    Test whether we can tell that an API does not exist.
    """
    assert not apis.api_exists(GARBAGE_API_ID)


def test_del_api():
    """
    Test whether we can delete an API.
    """
    create_test_api()
    assert apis.api_exists(apis.TEST_API_ID)
    apis.del_api(apis.TEST_API_ID)
    assert not apis.api_exists(apis.TEST_API_ID)


def test_fetch_APIs(api):
    """
    We assume the API db must have at least one API!
    """
    api_list = apis.fetch_APIs()
    assert(isinstance(api_list, list))
    assert(len(api_list) > 0)


def test_fetch_APIs_as_dict(api):
    """
    We assume the API db must have at least one API!
    """
    api_dict = apis.fetch_APIs_as_dict()
    assert(isinstance(api_dict, dict))
    assert(len(api_dict) > 0)


# @pytest.mark.skip("We aren't using this feature and we need to figure out how to mock it."
def test_fetch_APIs_by_cat(api):
    """
    We will use a known API cat here.
    """
    api_list = apis.fetch_APIs(cat_code=apis.TEST_CAT_CODE)
    assert(isinstance(api_list, list))
    assert len(api_list) > 0
    for doc in api_list:
        # every api fetched should be of this cat:
        assert(doc[cqry.CAT_CODE] == apis.TEST_CAT_CODE)


def test_fetch_APIs_by_subset(api):
    """
    We will use a known API subset here.

    TODO: create API that does not belong to this subset
    """
    api_list = apis.fetch_APIs(subset_nm=apis.TEST_SUBSET)
    assert(isinstance(api_list, list))
    assert len(api_list) > 0
    for doc in api_list:
        # every api fetched should be of this cat:
        assert(doc[apis.API_SUBSET][apis.TEST_SUBSET] == 1)


def test_fetch_APIs_by_subset_as_dict(api):
    """
    Test that we can return a subset of APIs as a dict.
    """
    api_dict = apis.fetch_APIs_as_dict(subset_nm=apis.TEST_SUBSET)
    assert(isinstance(api_dict, dict))
    assert len(api_dict) > 0


def test_search_APIs(api):
    """
    See if we can search using regex. Look for whole string.
    """
    api_list = apis.search_APIs(apis.TEST_API_NM)
    assert len(api_list) >= 1


def test_search_APIs_partial(api):
    """
    See if we can search using regex. Look for part of a string.
    """
    api_list = apis.search_APIs(apis.TEST_API_NM[2:6])
    assert len(api_list) >= 1


def test_search_APIs_bad_str():
    """
    Assert we don't match bad API names.
    """
    api_list = apis.search_APIs(GARBAGE_API_NM)
    assert len(api_list) == 0
