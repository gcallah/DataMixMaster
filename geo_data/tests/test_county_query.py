import pytest

import geo_data.county_query as cqry


def test_fetch_counties():
    assert isinstance(cqry.fetch_counties(), dict)


def test_fetch_counties_by_state():
    state_dict = cqry.fetch_counties_by_state()
    assert isinstance(state_dict, dict)
    for state in state_dict:
        assert isinstance(state_dict[state], dict)


def test_fetch_state_counties():
    counties = cqry.fetch_state_counties(cqry.TEST_STATE)
