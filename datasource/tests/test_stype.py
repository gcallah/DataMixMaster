
"""
Tests for stype.py.
"""

import pytest
import random

import datasource.stype as styp


def test_get_stype_map():
    """
    The return should be a dict, and we always should have at least
    one valid type.
    """
    smap = styp.get_stype_map()
    assert(isinstance(smap, dict))
    assert(len(smap) > 0)

def test_get_valid_stypes():
    """
    The return should be a list, and we always should have at least
    one valid type.
    """
    types = styp.get_valid_stypes()
    assert(isinstance(types, list))
    assert(len(types) > 0)


def test_is_valid_stype():
    # We'd better hope "BAD STYPE!!!!" is never a valid stype!
    assert(styp.is_valid_stype("BAD STYPE!!!!") is False)
    good_stype = random.choice(styp.get_valid_stypes())
    assert(styp.is_valid_stype(good_stype) is True)
