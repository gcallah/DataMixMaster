
"""
Tests for stype.py.
"""

import pytest
import random

import dataset.stype as styp


def test_get_valid_stypes():
    assert(isinstance(styp.get_valid_stypes(), list))


def test_is_valid_stype():
    # We'd better hope "BAD STYPE!!!!" is never a valid stype!
    assert(styp.is_valid_stype("BAD STYPE!!!!") is False)
    good_stype = random.choice(styp.get_valid_stypes())
    assert(styp.is_valid_stype(good_stype) is True)
