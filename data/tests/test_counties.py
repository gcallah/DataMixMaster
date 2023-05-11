import pytest

import data.counties as cts


def test_fetch_counties():
    assert isinstance(cts.fetch_counties(), list)
