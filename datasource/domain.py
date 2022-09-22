"""
This contains domain info and the Domain class.
"""

# domain types
TOTAL = 'total'
CUMULATIVE = 'cumulative'
PCNT_CHANGE = 'percent change'
# we should eliminate all 'default' domains.
DEFAULT = 'default'
PCNT_OR_RATING = DEFAULT
PERCENT = 'percentage'
PRICE = 'price'
INDEX = 'index'

# Domain map, with handling in comments:
DOMAIN_MAP = {
    # TOTAL means we add 'em up to go to a longer period, and
    # divide to go to a shorter one:
    TOTAL: 'The column contains total amounts for the period.',
    # CUMULATIVE means we take the last value to go to a longer period,
    # and to go to a shorter period we do a linear interpolation
    # between the longer periods.
    CUMULATIVE: 'The column is a cumulative total up to that period.',
    # PCNT_CHANGE acts just like TOTAL when going from longer period
    # to a shorter one. When going from shorter to longer we treat
    # it like compounding interest.
    PCNT_CHANGE: 'The column is a percent change from the previous period.',
    # DEFAULT means just take the value of the longer period and use
    # it for each of the shorter periods, or take the average of values
    # for the shorter periods and use it for the longer period.
    DEFAULT: 'The column is a rate, rating or average.',
    PERCENT: 'The column is a percentage.',
    PRICE: 'The column is a price.',
    INDEX: 'The column is an index.',
}
VALID_DOMAINS = list(DOMAIN_MAP.keys())


def get_valid_domains() -> list:
    """
    So others can discover what they can use as domains.
    """
    return VALID_DOMAINS


def is_valid_domain(candidate: str) -> bool:
    """
    Check a candidate domain to see if it's valid.
    """
    return candidate in VALID_DOMAINS


def get_domain_map():
    return DOMAIN_MAP


class Domain():
    """
    Domains act like strings, but are wrapped in a class to ensure
    data consistency.
    We should never be doing gt or lt comparisons on these, so they aren't
    implemented.
    We also never expect these to be concatenated.
    """
    def __init__(self, val: str = DEFAULT):
        if not val:
            val = DEFAULT
        if not is_valid_domain(val):
            raise ValueError(f'Domain out of range: {val}.')
        self.val = val

    def __eq__(self, other):
        return self.val == other.val

    def __str__(self):
        return self.val

    def __repr__(self):
        return self.val

    def __len__(self):
        return len(self.val)

    def __hash__(self):
        return hash(self.val)

    def to_json(self):
        return self.val

    def from_json(self, json_rep):
        self.val = json_rep
