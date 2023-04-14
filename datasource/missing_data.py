"""
Copyright 2022 API MixMaster LLC. All rights reserved.
What to do with missing data in a data set?
"""

REMOVE = 'REMOVE'
LEAVE = 'LEAVE'
ZERO = 'ZERO'
INTER = 'INTER'
PREV = 'PREV'
NEXT = 'NEXT'

DESCR = 'description'
HANDLER = 'handler'


"""
I think these handlers will go away and we will use Pandas methods!
"""


def remove(prev_val, next_val):
    """
    We will use a return of `None` as a sign to remove the row.
    """
    return None


def use_nan(prev_val, next_val):
    return float('NaN')


def use_zero(prev_val, next_val):
    return 0.0


def use_prev(prev_val, next_val):
    return prev_val


def use_next(prev_val, next_val):
    return next_val


def interpolate(prev_val, next_val):
    if prev_val is None:
        return next_val
    elif next_val is None:
        return prev_val
    return (prev_val + next_val) / 2


MD_HANDLERS = {
    REMOVE:
        {DESCR: 'Remove the row with missing data',
         HANDLER: remove},
    LEAVE:
        {DESCR: 'Leave the row as is.',
         HANDLER: use_nan},
    ZERO:
        {DESCR: 'Insert a zero',
         HANDLER: use_zero},
    PREV:
        {DESCR: 'Use the previous value',
         HANDLER: use_prev},
    NEXT:
        {DESCR: 'Use the next value',
         HANDLER: use_next},
}


def calc_missing_val(md_code, prev_val, next_val):
    """
    Not every handler needs prev and next, but we will always
    pass them to keep the function signature uniform.
    """
    return MD_HANDLERS[md_code][HANDLER](prev_val, next_val)


def is_valid_md_handling(md_code):
    return md_code in MD_HANDLERS


def get_missing_data_map():
    handling_map = {}
    for key, val in MD_HANDLERS.items():
        handling_map[key] = val[DESCR]
    return handling_map


def missing_data_descr():
    descr = ''
    for handler, hdescr in get_missing_data_map().items():
        descr += f'{handler}: {hdescr}\n'
    return descr
