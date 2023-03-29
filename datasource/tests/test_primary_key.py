
"""
Tests for primary_key.py.
"""

import datasource.primary_key as pk


def test_is_valid_key_type():
    for kt in pk.KEY_TYPES:
        assert pk.is_valid_key_type(kt)


def test_is_not_valid_key_type():
    assert not pk.is_valid_key_type('Not a valid key type!')


def test_get_key_type_map():
    assert isinstance(pk.get_key_type_map(), dict)


def test_get_default_pk_nm():
    assert isinstance(pk.get_default_pk_nm(), str)
