
"""
Tests for our missing data handlers module.
"""
import datasource.missing_data as md


def test_get_choices():
    assert isinstance(md.get_choices(), dict)


def test_is_valid():
    assert md.is_valid(md.REMOVE)


def test_is_not_valid():
    assert not md.is_valid('Nonsense MD handler')


def test_get_descr():
    assert isinstance(md.get_descr(), str)
