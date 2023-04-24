
"""
Tests for ltv_ranges.py.
"""


import hmda.fields as flds

RANGE_EXAMPLE = flds.LOAN_AMT
NOT_RANGE_EXAMPLE = flds.RACE


def test_get_flds():
    assert isinstance(flds.get_flds(), dict)


def test_is_range_fld():
    assert flds.is_range_fld(RANGE_EXAMPLE)


def test_is_not_range_fld():
    assert not flds.is_range_fld(NOT_RANGE_EXAMPLE)


def test_get_low_val():
    for key in flds.get_choices(RANGE_EXAMPLE):
        assert isinstance(flds.get_low_val(RANGE_EXAMPLE, key), (int, float))


def test_get_low_val_not_range():
    for key in flds.get_choices(NOT_RANGE_EXAMPLE):
        assert flds.get_low_val(NOT_RANGE_EXAMPLE, key) is None


def test_get_high_val():
    for key in flds.get_choices(RANGE_EXAMPLE):
        assert isinstance(flds.get_high_val(RANGE_EXAMPLE, key), (int, float))


def test_get_high_val_not_range():
    for key in flds.get_choices(NOT_RANGE_EXAMPLE):
        assert flds.get_high_val(NOT_RANGE_EXAMPLE, key) is None


def test_is_valid_choice():
    for fld in flds.FIELDS:
        for choice in flds.get_choices(fld):
            assert flds.is_valid_choice(fld, choice)


def test_is_not_valid_choice():
    assert not flds.is_valid_choice(flds.LTV, 'Not a valid choice!')


def test_get_choices():
    assert isinstance(flds.get_choices(flds.LTV), dict)
