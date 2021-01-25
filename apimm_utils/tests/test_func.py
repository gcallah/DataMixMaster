# Copyright © 2021 API MixMaster LLC. All rights reserved.
"""
Tests func.py.
"""
from apimm_utils.func import compose


def test_compose():
    """
    Test composing several functions. Leftmost applies first.
    """

    assert compose([lambda x: x + 1,
                    lambda x: 2 * x,
                    lambda x: x * x])(3) == 64


def test_compose_one():
    """
    Test composition where there's only one function to compose.
    """

    assert compose([lambda x: x + 1])(3) == 4


def test_compose_none():
    """
    Test composition where there are no functions to compose.
    """

    assert compose([])(3) == 3
