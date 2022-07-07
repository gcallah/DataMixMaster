# Copyright 2021 API MixMaster LLC. All rights reserved.
import pytest

import aql.aql_entities as aent

TEST_NAME = 'AQL test object'
TEST_DICT = {TEST_NAME: aent.AQLObject(TEST_NAME)}
TEST_LIST = [TEST_NAME]


@pytest.fixture(scope='function')
def new_aql_obj():
    return aent.AQLObject(TEST_NAME)


def test_aql_obj_init():
    assert isinstance(aent.AQLObject(TEST_NAME), aent.AQLObject)


def test_aql_obj_bad_init():
    """
    name not a string? punt!
    """
    with pytest.raises(TypeError):
        aent.AQLObject(453)


def test_aql_obj_str(new_aql_obj):
    assert isinstance(str(new_aql_obj), str)


def test_aql_obj_eq(new_aql_obj):
    assert new_aql_obj == aent.AQLObject(TEST_NAME)


def test_aql_obj_exec(new_aql_obj):
    assert new_aql_obj.exec() is not None


def test_aql_dict_init():
    assert isinstance(aent.AQLDict(TEST_NAME, TEST_DICT), aent.AQLDict)


def test_aql_dict_bad_init():
    """
    components not a dict? punt!
    """
    with pytest.raises(TypeError):
        aent.AQLDict(TEST_NAME, 453)


def test_aql_dict_exec():
    ad = aent.AQLDict(TEST_NAME, TEST_DICT)
    exec_res = ad.exec()
    for key in exec_res:
        assert exec_res[key] is not None


def test_aql_pipe_dict_init():
    assert isinstance(aent.PipelineAQLDict(TEST_NAME, TEST_DICT, TEST_LIST),
                      aent.PipelineAQLDict)


def test_aql_pipe_dict_init_bad_list():
    with pytest.raises(TypeError):
        aent.PipelineAQLDict(TEST_NAME, TEST_DICT, 'Not a list!')


def test_aql_pipe_dict_init_bad_len():
    """
    We can't have more components than orders.
    """
    with pytest.raises(ValueError):
        aent.PipelineAQLDict(TEST_NAME, TEST_DICT, [])


def test_aql_pipe_dict_exec():
    """
    Every component should be execed, and get its own entry in result.
    """
    ap = aent.PipelineAQLDict(TEST_NAME, TEST_DICT, TEST_LIST)
    result = ap.exec()
    for key in TEST_DICT:
        assert key in result


def test_aql_field_exec():
    """
    These objects, when exec'ed, return their value.
    """
    af = aent.AQLField(TEST_NAME, 'arbitrary value')
    assert af.exec() == 'arbitrary value'

