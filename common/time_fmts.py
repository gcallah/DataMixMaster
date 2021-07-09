"""
Copyright 2021 API MixMaster LLC. All rights reserved.
Date and time formatting.

Attributes
----------
TYPE_TO_DATE_FORMAT : dict
    Dictionary mapping period code
    - period code is a string such as "M" or "D"
    - date format is a strftime-formatted string
"""
DAY = 'D'
WEEK = 'W'
MONTH = 'M'
QUARTER = 'Q'
YEAR = 'Y'

# VALID_PERIODS is used for testing:
VALID_PERIODS = [DAY, WEEK, MONTH, QUARTER, YEAR]

TYPE_TO_DATE_FORMAT = {
    DAY: '%Y-%m-%d',
    WEEK: '%Y-%m-%d',
    MONTH: '%Y-%m',
    QUARTER: '%Y-%m',
    YEAR: '%Y'
}

PERIOD_CHAR = 1


def get_date_fmt(date_code):
    """
    The date code should be a pandas date code like
    '7D' or '3M'.
    We will (at present) just use date_code[PERIOD_CHAR] to
    return a date format... but that may change!
    Pre-condition: input is a string > PERIOD_CHARs long.
    Post-condition: return will be a valid Python format string,
        or None if date_code is not valid.
    """
    assert len(date_code) > PERIOD_CHAR
    return TYPE_TO_DATE_FORMAT.get(date_code[PERIOD_CHAR], None)
