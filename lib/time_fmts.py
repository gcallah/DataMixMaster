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
BEG_MONTH = 'MS'
END_MONTH = 'M'
QUARTER = 'Q'
BEG_YEAR = 'YS'
END_YEAR = 'Y'

TYPE_TO_DATE_FORMAT = {
    DAY: '%Y-%m-%d',
    WEEK: '%Y-%m-%d',
    BEG_MONTH: '%Y-%m',
    END_MONTH: '%Y-%m',
    QUARTER: '%Y-%m',
    BEG_YEAR: '%Y',
    END_YEAR: '%Y'
}
