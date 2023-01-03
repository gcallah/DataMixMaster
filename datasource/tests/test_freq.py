
"""
Tests for freq.py.
"""

import pytest
import random

import datasource.freq as frq

# We'd better hope "BAD FREQ!!!!" is never a valid freq!
BAD_FREQ = 'BAD FREQ!!!!'

# This might change!
FREQ_LEN = 2  # all freqs should map to 2 char strings


def test_get_rolling_window_sz():
    assert frq.get_rolling_window_sz(frq.QUARTERLY, frq.MONTHLY) > 0


def test_get_rolling_window_sz_bad_freq():
    assert frq.get_rolling_window_sz(BAD_FREQ, frq.MONTHLY) is None


def test_get_unit():
    """
    Just testing a handful of these is plenty:
    """
    assert frq.get_unit('1M') == 'M'
    assert frq.get_unit('1Q') == 'Q'
    assert frq.get_unit('1Y') == 'Y'


def test_get_freq():
    """
    Just testing a handful of these is plenty:
    """
    assert frq.get_freq('1M') == 1
    assert frq.get_freq('3M') == 3
    assert frq.get_freq('7Y') == 7


def test_is_valid_date_shift1():
    assert frq.is_valid_date_shift('1M')


def test_is_valid_date_shift2():
    assert frq.is_valid_date_shift('-1M')


def test_is_valid_date_shift3():
    assert frq.is_valid_date_shift('-9999Y')


def test_is_invalid_date_shift1():
    assert not frq.is_valid_date_shift('1F')


def test_is_invalid_date_shift2():
    assert not frq.is_valid_date_shift('-1')


def test_is_invalid_date_shift3():
    assert not frq.is_valid_date_shift('Y')


def test_freq_good_init():
    for freq in frq.VALID_FREQS:
        assert isinstance(frq.Freq(freq), frq.Freq)


def test_freq_bad_init():
    with pytest.raises(ValueError):
        frq.Freq(BAD_FREQ)


def test_freq_str():
    for freq in frq.VALID_FREQS:
        assert(frq.is_valid_freq(str(frq.Freq(freq))))


def test_freq_len():
    for freq in frq.VALID_FREQS:
        assert(len(frq.Freq(freq)) == FREQ_LEN)


def test_get_freq_map():
    """
    The return should be a dict, and we always should have at least
    one valid type.
    """
    fmap = frq.get_freq_map()
    assert(isinstance(fmap, dict))
    assert(len(fmap) > 0)


def test_get_valid_freqs():
    """
    The return should be a list, and we always should have at least
    one valid type.
    """
    types = frq.get_valid_freqs()
    assert(isinstance(types, list))
    assert(len(types) > 0)


def test_is_invalid_freq():
    assert(frq.is_valid_freq(BAD_FREQ) is False)


def test_is_valid_freq():
    good_freq = random.choice(frq.get_valid_freqs())
    assert(frq.is_valid_freq(good_freq) is True)


def test_adj_freq():
    """
    This little func just adds a '1' at the start if it's
    missing.
    """
    freq_val = frq.adj_freq('1M')
    assert freq_val == '1M'
    freq_val = frq.adj_freq('M')
    assert freq_val == '1M'
