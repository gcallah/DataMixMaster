
"""
Tests for freq.py.
"""

import pytest
import random

import data.freq as frq

# We'd better hope "BAD FREQ!!!!" is never a valid freq!
BAD_FREQ = 'BAD FREQ!!!!'

# This might change!
FREQ_LEN = 2  # all freqs should map to 2 char strings


"""
A variety of tests for get_days_in_period():
should be plenty to ensure it is correct.
"""

def test_get_days_in_period_days():
    assert frq.get_days_in_period('3D') == 3


def test_get_days_in_period_days_neg():
    assert frq.get_days_in_period('-3D') == -3


def test_get_days_in_period_week():
    assert frq.get_days_in_period('1W') == frq.DAYS_PER_WEEK


def test_get_days_in_period_month():
    assert frq.get_days_in_period('1M') == frq.DAYS_PER_MONTH


def test_get_days_in_period_2months():
    assert frq.get_days_in_period('2M') == frq.DAYS_PER_MONTH * 2


def test_get_days_in_period_qtr():
    assert frq.get_days_in_period('1Q') == frq.DAYS_PER_QTR


def test_get_days_in_period_year():
    assert frq.get_days_in_period('4Y') == frq.DAYS_PER_YEAR * 4


def test_get_rolling_window_sz_y2q():
    """
    These windows always need to be ints!
    """
    window_sz = frq.get_rolling_window_sz(frq.ANNUALLY, frq.QUARTERLY)
    assert isinstance(window_sz, int)
    assert window_sz >= frq.QTRS_PER_YEAR


def test_get_rolling_window_sz_y2m():
    """
    These windows always need to be ints!
    """
    window_sz = frq.get_rolling_window_sz(frq.ANNUALLY, frq.MONTHLY)
    assert isinstance(window_sz, int)
    assert window_sz >= frq.MONTHS_PER_YEAR


def test_get_rolling_window_sz_y2w():
    """
    These windows always need to be ints!
    """
    window_sz = frq.get_rolling_window_sz(frq.ANNUALLY, frq.WEEKLY)
    assert isinstance(window_sz, int)
    assert window_sz >= frq.WEEKS_PER_YEAR


def test_get_rolling_window_sz_y2d():
    """
    These windows always need to be ints!
    """
    window_sz = frq.get_rolling_window_sz(frq.ANNUALLY, frq.DAILY)
    assert isinstance(window_sz, int)
    assert window_sz >= frq.DAYS_PER_YEAR


def test_get_rolling_window_sz_q2m():
    """
    These windows always need to be ints!
    """
    window_sz = frq.get_rolling_window_sz(frq.QUARTERLY, frq.MONTHLY)
    assert isinstance(window_sz, int)
    assert window_sz >= frq.MONTHS_PER_QTR


def test_get_rolling_window_sz_q2w():
    """
    These windows always need to be ints!
    """
    window_sz = frq.get_rolling_window_sz(frq.QUARTERLY, frq.WEEKLY)
    assert isinstance(window_sz, int)
    assert window_sz >= frq.WEEKS_PER_QTR


def test_get_rolling_window_sz_q2d():
    """
    These windows always need to be ints!
    """
    window_sz = frq.get_rolling_window_sz(frq.QUARTERLY, frq.DAILY)
    assert isinstance(window_sz, int)
    assert window_sz >= frq.DAYS_PER_QTR


def test_get_rolling_window_sz_m2w():
    """
    These windows always need to be ints!
    """
    window_sz = frq.get_rolling_window_sz(frq.MONTHLY, frq.WEEKLY)
    assert isinstance(window_sz, int)
    assert window_sz >= frq.WEEKS_PER_MONTH


def test_get_rolling_window_sz_m2d():
    """
    These windows always need to be ints!
    """
    window_sz = frq.get_rolling_window_sz(frq.MONTHLY, frq.DAILY)
    assert isinstance(window_sz, int)
    assert window_sz > 28
    assert window_sz < 33


def test_get_rolling_window_sz_w2d():
    """
    These windows always need to be ints!
    """
    window_sz = frq.get_rolling_window_sz(frq.WEEKLY, frq.DAILY)
    assert isinstance(window_sz, int)
    assert window_sz >= frq.DAYS_PER_WEEK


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
        assert frq.is_valid_freq(str(frq.Freq(freq)))


def test_freq_len():
    for freq in frq.VALID_FREQS:
        assert len(frq.Freq(freq)) == FREQ_LEN


def test_get_choices():
    """
    The return should be a dict, and we always should have at least
    one valid type.
    """
    choices = frq.get_choices()
    assert isinstance(choices, dict)
    assert len(choices) > 0


def test_get_valid_freqs():
    """
    The return should be a list, and we always should have at least
    one valid type.
    """
    types = frq.get_valid_freqs()
    assert isinstance(types, list)
    assert len(types) > 0


def test_is_invalid_freq():
    assert frq.is_valid_freq(BAD_FREQ) is False


def test_is_valid_freq():
    good_freq = random.choice(frq.get_valid_freqs())
    assert frq.is_valid_freq(good_freq) is True


def test_adj_freq():
    """
    This little func just adds a '1' at the start if it's
    missing.
    """
    freq_val = frq.adj_freq('1M')
    assert freq_val == '1M'
    freq_val = frq.adj_freq('M')
    assert freq_val == '1M'
