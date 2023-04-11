
"""
Tests for ltv_ranges.py.
"""


import hmda.fld_choices as fldc


def test_is_valid_choice():
    for fld in fldc.FLD_CHOICES:
        for choice in fldc.get_choices(fld):
            assert fldc.is_valid_choice(fld, choice)


def test_is_not_valid_choice():
    assert not fldc.is_valid_choice(fldc.LTV, 'Not a valid choice!')


def test_get_choices():
    assert isinstance(fldc.get_choices(fldc.LTV), dict)
