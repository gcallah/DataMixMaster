"""
This contains domain info and the Domain class.
"""

VALID_DOMAINS = []


def get_valid_domains() -> list:
    """
    So others can discover what they can use as types.
    """
    return VALID_DOMAINS


def is_valid_domain(candidate: str) -> bool:
    """
    Check a candidate stype to see if it's really one.
    """
    return candidate in VALID_DOMAINS


class Domain():
    """
    Domains act like strings, but are wrapped in a class to ensure
    data consistency.
    We should never be going gt or lt comparisons on these, so they aren't
    implemented.
    We also never expect these to be concatenated.
    """
    def __init__(self, val):
        if not is_valid_domain(val):
            raise ValueError(f'Domain out of range: {val}.')
        self.val = val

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

    def to_json(self):
        return self.val
