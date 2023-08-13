
"""
Tests for extract module.
"""
import ETL.extract as ext


def test_is_valid_method():
    for method in ext.SOURCE_TYPES:
        assert ext.is_valid_method(method)


def test_is_not_valid_method():
    assert not ext.is_valid_method("This ain't no method!")
