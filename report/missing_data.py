"""
Copyright 2022 API MixMaster LLC. All rights reserved.
What to do with missing data in a data set?
"""

NAN = 'NAN'
ZERO = 'ZERO'
INTER = 'INTER'
PREV = 'PREV'
NEXT = 'NEXT'

VALID_HANDLINGS_MAP = {
    NAN: 'Use NaN (not a number)',
    ZERO: 'Insert a zero',
    INTER: 'Interpolate between surrounding values',
    PREV: 'Use previous value',
    NEXT: 'Use next value',
}


def is_valid_md_handling(md_code):
    return md_code in VALID_HANDLINGS_MAP


def get_missing_data_map():
    return VALID_HANDLINGS_MAP
