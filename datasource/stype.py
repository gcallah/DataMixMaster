"""
This contains stype info and the SType class.
"""

STYPE = "stype"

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

STYPE_MAP = {
    DAILY: 'Daily',
    WEEKLY: 'Weekly',
    MONTHLY: 'Monthly',
    QUARTERLY: 'Quarterly',
    ANNUALLY: 'Annually',
}

VALID_STYPES = list(ALT_VAL_TO_VAL.keys())


def get_stype_map() -> dict:
    """
    To support an endpoint that maps codes to their meaning.
    """
    return STYPE_MAP


def get_valid_stypes() -> list:
    """
    So others can discover what they can use as types.
    """
    return VALID_STYPES


def is_valid_stype(candidate: str) -> bool:
    """
    Check a candidate stype to see if it's really one.
    """
    return candidate in VALID_STYPES


def adj_freq(sval):
    # If the inferred frequency is '1X' where X is the frequency unit,
    # pandas omits the '1' and returns just 'X'. We add the '1' back
    # in this case.
    if not sval[FREQ_LOC].isdigit():
        sval = '1' + sval
    return sval


class SType():
    """
    STypes act like strings, but are wrapped in a class to ensure
    data consistency.
    We should never be going gt or lt comparisons on these, so they aren't
    implemented.
    We also never expect these to be concatenated.
    """
    def __init__(self, sval):
        if isinstance(sval, SType):  # for backwards compatibility
            sval = sval.val
        sval = adj_freq(sval)
        sval = ALT_VAL_TO_VAL.get(sval, sval)  # a bad val comes back to you!
        if not is_valid_stype(sval):
            raise ValueError(f'SType out of range: {sval}.')
        self.val = sval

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
