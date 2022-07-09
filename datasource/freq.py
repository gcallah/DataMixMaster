"""
This stuff used to be called `stype` when we though we would deal with multiple
dtypes... but since we are dealing just with time series data, we are renaming
it `freq`. But the transition may be a little painful, and some `stype` lingo
might survive a little while.
"""

STYPE = 'stype'
FREQ = 'freq'

VALID_DATE_UNITS = ['D', 'W', 'M', 'Q', 'Y']

# The alt values below are used in Pandas.
# They might "leak" in here occasionally: np!
# We'll just change 'em to our values!
# Also, we may have to emit them.

DAILY = '1D'
WEEKLY = '7D'
ALT_WEEKLY = '1W'
MONTHLY = '1M'
ALT_MONTHLY = '1MS'
QUARTERLY = '1Q'
ANNUALLY = '1Y'
ALT_ANNUALLY = '1YS'

ALT_VAL_TO_VAL = {
    DAILY: DAILY,
    WEEKLY: WEEKLY,
    ALT_WEEKLY: WEEKLY,
    MONTHLY: MONTHLY,
    ALT_MONTHLY: MONTHLY,
    QUARTERLY: QUARTERLY,
    ANNUALLY: ANNUALLY,
    ALT_ANNUALLY: ANNUALLY,
}

FREQ_LOC = 0
UNIT_LOC = 1

FREQ_MAP = {
    DAILY: 'Daily',
    WEEKLY: 'Weekly',
    MONTHLY: 'Monthly',
    QUARTERLY: 'Quarterly',
    ANNUALLY: 'Annually',
}

VALID_FREQS = list(ALT_VAL_TO_VAL.keys())


def is_valid_date_shift(shift: str):  # noqa CFQ004
    """
    This probably all could (and should) be done with a regex!
    """
    if len(shift) < 2:
        return False
    if shift[0] == '-':  # minus sign OK to start!
        if len(shift) < 3:
            return False
        shift = shift[1:]
    if not shift[0].isdigit():  # at least one digit!
        return False
    i = 1
    while i < len(shift) and shift[i].isdigit():
        i += 1
    if i >= len(shift):
        return False
    if shift[i] not in VALID_DATE_UNITS:
        return False
    if len(shift) > (i + 1):
        return False
    return True


def get_freq_map() -> dict:
    """
    To support an endpoint that maps codes to their meaning.
    """
    return FREQ_MAP


def get_valid_freqs() -> list:
    """
    So others can discover what they can use as types.
    """
    return VALID_FREQS


def is_valid_freq(candidate: str) -> bool:
    """
    Check a candidate freq to see if it's really one.
    """
    return candidate in VALID_FREQS


def adj_freq(fval):
    # If the inferred frequency is '1X' where X is the frequency unit,
    # pandas omits the '1' and returns just 'X'. We add the '1' back
    # in this case.
    if not fval[FREQ_LOC].isdigit():
        fval = '1' + fval
    return fval


class Freq():
    """
    Frequencies act like strings, but are wrapped in a class to ensure
    data consistency.
    We should never be going gt or lt comparisons on these, so they aren't
    implemented.
    We also never expect these to be concatenated.
    """
    def __init__(self, fval):
        """
        Initing with another Freq should be eliminated!
        """
        if isinstance(fval, Freq):  # for backwards compatibility
            fval = fval.val
        fval = adj_freq(fval)
        fval = ALT_VAL_TO_VAL.get(fval, fval)  # a bad val comes back to you!
        if not is_valid_freq(fval):
            raise ValueError(f'Freq out of range: {fval}.')
        self.val = fval

    def __str__(self):
        return self.val

    def __repr__(self):
        return self.val

    def __len__(self):
        return len(self.val)

    def __eq__(self, other):
        if isinstance(other, str):
            return self.val == other
        else:
            return self.val == other.val

    def __getitem__(self, index):
        """
        For backwards compatibility with code still treating this like a simple
        string.
        """
        return self.val[index]

    def to_json(self):
        return self.val

    def get_freq(self):
        return int(self.val[FREQ_LOC])

    def get_unit(self):
        return self.val[UNIT_LOC]
