
"""
This file will deal with recording the order and selection status of
the various sections of a report (e.g., graph, data, stats, etc.).
"""

NAME = 'name'
TEXT = 'text'
ENABLED = 'enabled'
MAND_FLDS = [NAME, TEXT, ENABLED]

GRAPH = 'Graph'
SECT_NAMES = [GRAPH, 'Data Table', 'Statistical Summary', 'Correlations']


def is_valid_sect_name(sect_name):
    return sect_name in SECT_NAMES


class RptSections:
    def __init__(self, sects_in_order: list):
        if not sects_in_order:
            raise ValueError('At least one section must be passed to '
                             'make a report.')
        for sect in sects_in_order:
            for fld in MAND_FLDS:
                if fld not in sect:
                    raise ValueError(f'Mandatory field {fld=} missing '
                                     'from report sections.')
