import json

import pytest

import datasource.category as cat

TEST_CODE = 'iuahw'

@pytest.fixture(scope='function')
def new_cat():
    return cat.Category(TEST_CODE, 'Test name')


def test_create_cat(new_cat):
    assert new_cat.get_id() == TEST_CODE


def test_get_flds(new_cat):
    assert isinstance(new_cat.get_dict(), dict)


def test_get_descr(new_cat):
    assert isinstance(new_cat.get_descr(), str)


def test_to_json(new_cat):
    """
    `json.dumps()` will throw an exception on invalid json.
    """
    json_str = json.dumps(new_cat.to_json())
    assert(isinstance(json_str, str))
