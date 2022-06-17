"""
This module tests our code for managing API categories.
"""
import pytest

import data.countries as cntries


def test_fetch_cntries():
    countries = cntries.fetch_countries()
    assert(isinstance(countries, list))
    assert(len(countries) > 0)


def test_fetch_cntries_as_dict():
    countries = cntries.fetch_countries_as_dict()
    assert(isinstance(countries, dict))
    assert(len(countries) > 0)
