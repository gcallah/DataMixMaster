"""
This module tests our code for managing API categories.
"""
import pytest

import data.states as sts


def test_fetch_sts():
    states = sts.fetch_states()
    assert(isinstance(states, list))
    assert(len(states) > 0)


def test_fetch_sts_as_dict():
    states = sts.fetch_states_as_dict()
    assert(isinstance(states, dict))
    assert(len(states) > 0)
