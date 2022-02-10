"""
This will contain stype info. Soon stypes will be objects!
"""

DAILY = '1D'
WEEKLY = '7D'
MONTHLY = '1M'
QUARTERLY = '1Q'
ANNUALLY = '1Y'


def get_valid_stypes() -> list:
    """
    So others can discover what they can use in this field.
    """
    return [DAILY, WEEKLY, MONTHLY, QUARTERLY, ANNUALLY]


def is_valid_stype(candidate: str) -> bool:
    """
    Check a candidate stype to see if it's really one.
    """
    return candidate in get_valid_stypes()
