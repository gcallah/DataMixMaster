"""
This stuff used to be called `stype` when we though we would deal with multiple
dtypes... but since we are dealing just with time series data, we are renaming
it `freq`. But the transition may be a little painful, and some `stype` lingo
might survive a little while.
"""
import re

from common.api_consts import STYPE  # noqa F401
from common.constants import FREQ  # noqa F401

from backendcore.common.time_fmts import (
    DAYS_PER_MONTH,
    DAYS_PER_QTR,
    DAYS_PER_WEEK,
    DAYS_PER_YEAR,
    MONTHS_PER_QTR,
    MONTHS_PER_YEAR,
    QTRS_PER_YEAR,
    WEEKS_PER_MONTH,
    WEEKS_PER_QTR,
    WEEKS_PER_YEAR,
    period_days,
)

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

DEF_FREQ = MONTHLY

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
    ANNUALLY: 'Annual',
}

VALID_FREQS = list(ALT_VAL_TO_VAL.keys())

valid_units_str = ''
for unit in VALID_DATE_UNITS:
    valid_units_str += unit
valid_shifts = re.compile(rf'-*[0-9]+[{valid_units_str}]')


def is_valid_date_shift(shift: str):
    return valid_shifts.fullmatch(shift) is not None


# what number should we use for a rolling average when going from
# longer to shorter time periods?
# we want to extend the window into the next period...
# we sometimes add 2 to account for rounding.
ROLLING_AVG_MAP = {
    (ANNUALLY, QUARTERLY): QTRS_PER_YEAR + 1,
    (ANNUALLY, MONTHLY): MONTHS_PER_YEAR + 1,
    (ANNUALLY, WEEKLY): int(WEEKS_PER_YEAR) + 2,
    (ANNUALLY, DAILY): int(DAYS_PER_YEAR) + 2,
    (QUARTERLY, MONTHLY): MONTHS_PER_QTR + 1,
    (QUARTERLY, WEEKLY): int(WEEKS_PER_QTR) + 2,
    (QUARTERLY, DAILY): int(DAYS_PER_QTR) + 2,
    (MONTHLY, WEEKLY): int(WEEKS_PER_MONTH) + 1,
    (MONTHLY, DAILY): int(DAYS_PER_MONTH) + 2,
    (WEEKLY, DAILY): int(DAYS_PER_WEEK) + 2,
}


def get_rolling_window_sz(longer_freq, shorter_freq):
    if (longer_freq, shorter_freq) in ROLLING_AVG_MAP:
        return ROLLING_AVG_MAP[(longer_freq, shorter_freq)]


def get_choices() -> dict:
    """
    To support an endpoint that maps codes to their meaning.
    """
    return FREQ_MAP


def get_valid_freqs() -> list:
    """
    So others can discover what they can use as types.
    """
    return VALID_FREQS


def get_default():
    return DEF_FREQ


def is_valid(freq: str) -> bool:
    """
    Check a candidate freq to see if it's really one.
    """
    return freq in VALID_FREQS


# pandas >= 2.2 wants month/quarter/year-END offsets spelled 'ME', 'QE',
# 'YE' when resampling a DatetimeIndex ('M', 'Q', 'Y' are deprecated there,
# but remain the right spelling for periods, e.g. to_period('Q')).
END_OFFSET_RE = re.compile(r'^(\d*)([MQY])$')


def to_resample_offset(freq: str) -> str:
    """
    Translate one of our frequencies (e.g. '1Q') into the offset alias
    pandas expects for resampling a DatetimeIndex (e.g. '1QE').
    Others ('7D', '1MS', '1W', ...) pass through unchanged.
    """
    return END_OFFSET_RE.sub(r'\1\2E', freq)


def is_valid_freq(freq: str) -> bool:
    """
    For backwards compatibility: should be eliminated.
    """
    return is_valid(freq)


def adj_freq(fval):
    # If the inferred frequency is '1X' where X is the frequency unit,
    # pandas returns just 'X'. We add the '1' back in this case.
    if not fval[FREQ_LOC].isdigit():
        fval = '1' + fval
    return fval


def get_freq(freq: str) -> int:
    return int(freq[FREQ_LOC])


def get_unit(freq: str):
    return freq[UNIT_LOC]


def get_days_in_period(period):
    """
    Sometimes these periods are negative shifts... so we gotta check for that
    first!
    """
    direction = 1
    if period[0] == '-':
        direction = -1
        period = period[1:]  # delete the '-'
    unit = get_unit(period)
    freq = get_freq(period)
    return period_days(unit) * freq * direction


def freq_descr():
    descr = ''
    for val, fdescr in get_choices().items():
        descr += f'{val}: {fdescr}\n'
    return descr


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
