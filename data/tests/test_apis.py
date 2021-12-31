"""
This file tests our API database code.
"""
import pytest

import data.db_connect as dbc
import data.apis as apis
from data.cats import A_KNOWN_CAT_NM, CAT_NM


TEST_API_ID = '-1'
GARBAGE_API_ID = 'an api id we would never use'


@pytest.fixture(scope='function')
def api():
    """
    Creates an API for the tests. Deletes it after the test is finished.
    """
    if dbc.USE_MONGO:
        apis.create_API(TEST_API_ID)
        yield
        apis.del_API(TEST_API_ID)


def test_API_exists(api):
    """
    Test whether we can tell that an API exists or not.
    """
    if dbc.USE_MONGO:
        assert apis.API_exists(TEST_API_ID)
        assert not apis.API_exists(GARBAGE_API_ID)


def test_del_API():
    """
    Test whether we may delete an API.
    """
    if dbc.USE_MONGO:
        apis.create_API(TEST_API_ID)
        assert apis.API_exists(TEST_API_ID)
        apis.del_API(TEST_API_ID)
        assert not apis.API_exists(TEST_API_ID)


def test_fetch_APIs(api):
    """
    We assume the API db must have at least one API!
    """
    if dbc.USE_MONGO:
        api_list = apis.fetch_APIs()
        assert(isinstance(api_list, list))
        assert(len(api_list) > 0)


@pytest.mark.skip(
    "Skipping until we develop a fixture to insert test data."
)
def test_fetch_APIs_as_dict():
    """
    We assume the API db must have at least one API!
    """
    if dbc.USE_MONGO:
        api_dict = apis.fetch_APIs_as_dict()
        assert(isinstance(api_dict, dict))
        assert(len(api_dict) > 0)


@pytest.mark.skip(
    "Skipping until we develop a fixture to insert test data."
)
def test_fetch_APIs_by_cat():
    """
    We will use a known API cat here.
    """
    if dbc.USE_MONGO:
        api_list = apis.fetch_APIs_by_cat(A_KNOWN_CAT_NM)
        assert(isinstance(api_list, list))
        for api in api_list:
            # every api fetched should be of this cat:
            assert(api[CAT_NM] == A_KNOWN_CAT_NM)
