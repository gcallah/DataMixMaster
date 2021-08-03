
"""
Test suite for our params module.
"""
import propargs.propargs as pa

import common.params as prms

TEST_DICT = {"prop": "value"}


def test_create_props():
    assert isinstance(prms.create_props('test'), pa.PropArgs)


def test_create_props_w_dict():
    assert isinstance(prms.create_props('test',
                                        contents=prms.dict2params(TEST_DICT)),
                      pa.PropArgs)


def test_get_prop():
    prms.create_props('test',
                      contents=prms.dict2params(TEST_DICT))
    assert prms.get_prop("prop") == "value"


def test_to_dict():
    props = prms.create_props('test',
                              contents=prms.dict2params(TEST_DICT))
    new_dict = prms.to_dict(props)
    assert "prop" in new_dict
