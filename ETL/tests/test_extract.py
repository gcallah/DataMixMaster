
"""
Tests for extract module.
"""
import ETL.extract as ext


def test_is_valid_type():
    for src_type in ext.SOURCE_TYPES:
        assert ext.is_valid_type(src_type)


def test_is_not_valid_type():
    assert not ext.is_valid_type("This ain't no type!")
