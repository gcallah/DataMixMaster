
"""
Tests for data_fmts.py.
"""
import datasource.data_fmts as dfmt


def test_get_valid_fmts():
    fmts = dfmt.get_valid_fmts()
    for fmt in fmts:
        assert dfmt.is_valid_fmt(fmt)
