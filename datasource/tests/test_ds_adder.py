
"""
Tests for api_adder.py.
"""
from random import choice
import pytest
import datasource.ds_adder as adder

BAD_SOURCE = "A very, very bad source!"
A_KEY = 'Some key'


def test_get_valid_sources():
    sources = adder.get_valid_sources()
    assert isinstance(sources, list)
    assert len(sources) > 0


def test_get_source_map():
    sources = adder.get_source_map()
    assert isinstance(sources, dict)
    assert len(sources) > 0


def test_get_form_flds():
    sources = adder.get_valid_sources()
    form_flds = adder.get_form_flds(choice(sources))  # pick a random source
    assert isinstance(form_flds, list)
    assert len(form_flds) > 0


def test_get_form_flds_bad_src():
    with pytest.raises(KeyError):
        adder.get_form_flds(BAD_SOURCE)


def test_extract_auth_key():
    """
    This function should remove the authorization key from the dictionary, and
    return it.
    """
    form_fields = {
        'name': 'Any name',
        adder.AUTH_KEY: A_KEY
    }
    key = adder.extract_auth_key(form_fields)
    assert key == A_KEY
    assert adder.AUTH_KEY not in form_fields
