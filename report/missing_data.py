"""
Copyright 2022 API MixMaster LLC. All rights reserved.
What to do with missing data in a data set?
"""

REMOVE = 'REMOVE'
NAN = 'NAN'
ZERO = 'ZERO'
INTER = 'INTER'
PREV = 'PREV'
NEXT = 'NEXT'

DESCR = 'description'
HANDLER = 'handler'

MD_HANDLERS = {
    REMOVE:
        {DESCR: 'Remove the row with missing data',
         HANDLER: None},
    NAN:
        {DESCR: 'Insert a NaN (not a number)',
         HANDLER: None},
    ZERO:
        {DESCR: 'Insert a zero',
         HANDLER: None},
    INTER:
        {DESCR: 'Interpolate between surrounding values',
         HANDLER: None},
    PREV:
        {DESCR: 'Use the previous value',
         HANDLER: None},
    NEXT:
        {DESCR: 'Use the next value',
         HANDLER: None},
}


def is_valid_md_handling(md_code):
    return md_code in MD_HANDLERS


def get_missing_data_map():
    handling_map = {}
    for key, val in MD_HANDLERS.items():
        handling_map[key] = val[DESCR]
    return handling_map
