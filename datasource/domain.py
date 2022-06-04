"""
This contains domain info and the Domain class.
"""

# domain types
TOTAL = 'total'
CUMULATIVE = 'cumulative'
PCNT_CHANGE = 'percent change'
DEFAULT = 'default'  # different for short-2-long and long-2-short
VALID_DOMAINS = [TOTAL, CUMULATIVE, PCNT_CHANGE, DEFAULT]

DOMAIN_MAP = {
    TOTAL: 'The column contains total amounts for the period.',
    CUMULATIVE: 'The column is a cumulative total up to that period.',
    PCNT_CHANGE: 'The column is a percent change from the previous period.',
    DEFAULT: 'The column is a percentage or a rating for that period.',
}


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
