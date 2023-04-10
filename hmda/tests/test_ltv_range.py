
"""
Tests for ltv_ranges.py.
"""


import hmda.ltv_ranges as ltv


def test_is_valid_ltv_range():
    for rng in ltv.VALID_LTV_RANGES:
        assert ltv.is_valid_ltv_range(rng)
