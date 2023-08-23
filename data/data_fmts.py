
"""
Track our I/O formats.
"""
FORMAT = 'format'
JSON = 'json'
CSV = 'csv'
HTML = 'html'
PTML = 'ptml'

VALID_FMTS = [JSON, CSV, HTML, PTML]


def get_default():
    return JSON


def is_valid(fmt):
    return fmt in VALID_FMTS


def is_valid_fmt(fmt):
    """
    For backwards compatibility.
    """
    return is_valid(fmt)


def get_valid_fmts():
    return VALID_FMTS
