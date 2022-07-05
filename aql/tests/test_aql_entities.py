# Copyright 2021 API MixMaster LLC. All rights reserved.
import pytest

import aql.aql_entities as aent

TEST_NAME = 'AQL test object'


@pytest.fixture(scope='function')
def new_aql_obj():
    return aent.AQLObject(TEST_NAME)


def test_aql_obj_init():
    assert isinstance(aent.AQLObject(TEST_NAME), aent.AQLObject)


def test_aql_obj_bad_init():
    with pytest.raises(TypeError):
        aent.AQLObject(453)


def test_aql_obj_str(new_aql_obj):
    assert isinstance(str(new_aql_obj), str)


def test_aql_obj_eq(new_aql_obj):
    assert new_aql_obj == aent.AQLObject(TEST_NAME)
