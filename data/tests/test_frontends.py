
"""
This is the test module for our frontends module.
"""

import data.frontends as fre


def test_get_valid_frontends():
    assert isinstance(fre.get_valid_frontends(), list)


def test_is_valid_frontend():
    for frend in fre.get_valid_frontends():
        assert fre.is_valid_frontend(frend)


def test_get_frontends_map():
    assert isinstance(fre.get_frontends_map(), dict)
