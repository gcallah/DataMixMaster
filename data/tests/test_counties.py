import pytest

import data.counties as cts


def test_fetch_counties():
    assert isinstance(cts.fetch_counties(), dict)


def test_fetch_counties_by_state():
    state_dict = cts.fetch_counties_by_state()
    assert isinstance(state_dict, dict)
    for state in state_dict:
        assert isinstance(state_dict[state], dict)
