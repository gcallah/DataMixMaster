"""
This contains stype info and the SType class.
"""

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

VAL_TO_ALT_VAL = {
    DAILY: DAILY,
    WEEKLY: WEEKLY,
    MONTHLY: ALT_MONTHLY,
    QUARTERLY: QUARTERLY,
    ANNUALLY: ALT_ANNUALLY,
}

FREQ_LOC = 0
UNIT_LOC = 1


def get_valid_stypes() -> list:
    """
    So others can discover what they can use as types.
    """
    return [DAILY, WEEKLY, MONTHLY, QUARTERLY, ANNUALLY]


def is_valid_stype(candidate: str) -> bool:
    """
    Check a candidate stype to see if it's really one.
    """
    return candidate in get_valid_stypes()


class SType():
    """
    STypes act like strings, but are wrapped in a class to ensure
    data consistency.
    We should never be going gt or lt comparisons on these, so they aren't
    implemented.
    We also never expect these to be concatenated.
    """
    def __init__(self, val: str):
        if val == ALT_WEEKLY:
            val = WEEKLY
        elif val == ALT_MONTHLY:
            val = MONTHLY
        if not is_valid_stype(val):
            raise ValueError(f'SType out of range: {val}.')
        self.val = val

    def __str__(self):
        return self.val

    def __repr__(self):
        return str(self)

    def __len__(self):
        return len(self.val)

    def __eq__(self, other):
        if isinstance(other, str):
            return self.val == other
        else:
            return self.val == other.val

    def to_json(self):
        return self.val

    def get_alt_val(self):
        """
        Alt vals are for passing into Pandas.
        """
        return VAL_TO_ALT_VAL[self.val]

    def get_freq(self):
        return self.val[FREQ_LOC]

    def get_unit(self):
        return self.val[UNIT_LOC]
