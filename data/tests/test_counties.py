import pytest

import data.counties as cts


def test_fetch_counties():
    assert isinstance(cts.fetch_counties(), dict)


def test_fetch_counties_as_state_dict():
    state_dict = cts.fetch_counties_as_state_dict()
    assert isinstance(state_dict, dict)
    for state in state_dict:
        assert isinstance(state_dict[state], dict)
