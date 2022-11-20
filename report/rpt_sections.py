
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
    """
    Tracks what sections the user wants for their report.
    We will take the order that the sections are in the list passed
    to the constructor to represent the order the user has chosen.
    I'm not really sure we need a class here. Maybe we'll turn this into a
    function that checks the list.
    """
    def __init__(self, sects_in_order: list):
        if not sects_in_order:
            raise ValueError('At least one section must be passed to '
                             'make a report.')
        for sect in sects_in_order:
            for fld in MAND_FLDS:
                if fld not in sect:
                    raise ValueError(f'Mandatory field {fld=} missing '
                                     'from report sections.')
            if fld == ENABLED and not isinstance(sect[fld], bool):
                raise TypeError('Enabled must be a bool.')
        self.sections = sects_in_order

    def get_sections(self):
        return self.sections
