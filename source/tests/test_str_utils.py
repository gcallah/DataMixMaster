# Copyright © 2021 API MixMaster LLC. All rights reserved.
"""
Tests str_utils.py.
"""
from source.str_utils import cap_words, is_true


def test_is_true():
    """
    Test that a we can see if a string says "true" (not regarding case).
    """
    assert is_true('true') is True
    assert is_true('True') is True
    assert is_true('tRuE') is True

    assert is_true('false') is False
    assert is_true('False') is False
    assert is_true('fAlSe') is False

    assert is_true('something else') is False


def test_cap_words():
    s = """
        hello I am a string. please capitalize all words in
        me. thank you!
    """

    assert cap_words(s) == """
        Hello I Am A String. Please Capitalize All Words In
        Me. Thank You!
    """
