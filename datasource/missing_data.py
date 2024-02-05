"""
What to do with missing data in a data set?
"""
from backendcore.data.form_filler import (
    DESCR,
)

REMOVE = 'REMOVE'
LEAVE = 'LEAVE'
ZERO = 'ZERO'
INTER = 'INTER'
PREV = 'PREV'
NEXT = 'NEXT'

MD_MAP = {
    REMOVE:
        {DESCR: 'Remove the row with missing data', },
    LEAVE:
        {DESCR: 'Leave the row as is', },
    ZERO:
        {DESCR: 'Insert a zero', },
    PREV:
        {DESCR: 'Use the previous value', },
    NEXT:
        {DESCR: 'Use the next value', },
}


def get_default():
    return REMOVE


def is_valid(md_code):
    return md_code in MD_MAP


def get_choices():
    handling_map = {}
    for key, val in MD_MAP.items():
        handling_map[key] = val[DESCR]
    return handling_map


def get_descr():
    descr = ''
    for handler, hdescr in get_choices().items():
        descr += f'{handler}: {hdescr}\n'
    return descr
