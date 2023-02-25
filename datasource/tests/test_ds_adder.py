
"""
Tests for api_adder.py.
"""
from random import choice

import pytest

import datasource.ds_adder as adder

BAD_SOURCE = "A very, very bad source!"
A_PHRASE = 'Some phrase'

SAMPLE_FLDS = {
    'auth_key': 'FAKE AUTH KEY',
    'creator': 'FRED',
    'name': '$ Exchange Rate (market+estimated)',
    'descr': 'This is a yearly average of daily rates.',
    'cite': 'St. Louis Federal Reserve Economic Data',
    'cat_code': 'CURRE',
    'stype': '1Y',
    'domain': 'default',
}


def test_from_dict_bad_src():
    with pytest.raises(KeyError):
        adder.from_dict(BAD_SOURCE, SAMPLE_FLDS)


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


def test_extract_pass_phrase():
    """
    This function should remove the pass phrase from the dictionary, and
    return it.
    """
    form_fields = {
        'name': 'Any name',
        adder.PASS_PHRASE: A_PHRASE
    }
    phrase = adder.extract_pass_phrase(form_fields)
    assert phrase == A_PHRASE
    assert adder.PASS_PHRASE not in form_fields
