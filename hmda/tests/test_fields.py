
"""
Tests for ltv_ranges.py.
"""


import hmda.fields as flds


def test_is_valid_choice():
    for fld in flds.FLD_CHOICES:
        for choice in flds.get_choices(fld):
            assert flds.is_valid_choice(fld, choice)


def test_is_not_valid_choice():
    assert not flds.is_valid_choice(flds.LTV, 'Not a valid choice!')


def test_get_choices():
    assert isinstance(flds.get_choices(flds.LTV), dict)
