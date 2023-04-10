"""
ltv_range.py: manages loan-to-value ratios.
"""

VALID_LTV_RANGES = {
    0: 'Under 50%',
    50: '50% to 70%',
    70: '70% to 90%',
    90: '90% to 100%',
    100: 'Over 100%',
}


def is_valid_ltv_range(ltv_range: int):
    return ltv_range in VALID_LTV_RANGES


def get_valid_ltv_ranges():
    return VALID_LTV_RANGES
