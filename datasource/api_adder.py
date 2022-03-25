
"""
This module supports adders outside this package adding APIs.
"""

import datasource.fred_source as fsrc
import datasource.wbank_source as wsrc


WBANK = wsrc.WBANK
FRED = fsrc.FRED

VALID_SOURCES = [FRED, WBANK]

FORM_FLDS = 'form fields'
FROM_DICT = 'from dict'


SOURCE_FUNCS = {
    FRED: {
        FORM_FLDS: fsrc.get_form_flds,
        FROM_DICT: fsrc.from_dict,
    },
    WBANK: {
        FORM_FLDS: wsrc.get_form_flds,
        FROM_DICT: wsrc.from_dict,
    }
}


def get_valid_sources():
    return VALID_SOURCES


def get_form_flds(source: str) -> list:
    """
    Get the form fields for `source`.
    """
    if source not in get_valid_sources():
        raise KeyError(f'Invalid form: {source}')
    return SOURCE_FUNCS[source][FORM_FLDS]()
