
"""
Test module for dtype.py.
"""
import datasource.dtype as dtyp


def test_is_valid_dtype():
    for dt in dtyp.VALID_DTYPES:
        assert dtyp.is_valid_dtype(dt)


def test_is_not_valid_dtype():
    assert not dtyp.is_valid_dtype('Not a valid dtype!')


def test_get_valid_dtypes():
    assert isinstance(dtyp.get_valid_dtypes(), list)
