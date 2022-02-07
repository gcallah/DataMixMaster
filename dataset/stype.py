"""
This will contain stype info. Soon stypes will be objects!
"""

DAILY = '1D'
WEEKLY = '7D'
MONTHLY = '1M'
QUARTERLY = '1Q'
ANNUALLY = '1Y'


def get_valid_stypes():
    """
    So others can discover what they can use in this field.
    """
    return [DAILY, WEEKLY, MONTHLY, QUARTERLY, ANNUALLY]
