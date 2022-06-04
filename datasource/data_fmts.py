
"""
Track our I/O formats.
"""
FORMAT = 'format'
JSON = 'json'
CSV = 'csv'
HTML = 'html'
PTML = 'ptml'

VALID_FMTS = [JSON, CSV, HTML, PTML]


def is_valid_fmt(fmt):
    return fmt in VALID_FMTS


def get_valid_fmts():
    return VALID_FMTS
