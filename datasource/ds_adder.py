
"""
This module supports adders outside this package adding APIs.
"""

import common.form_filler as ff
import datasource.data_source as dsrc
import datasource.fred_source as fsrc
import datasource.ncei_source as nsrc
import datasource.wbank_source as wsrc


NO_PERMISSION = dsrc.NO_PERMISSION

WBANK = wsrc.WBANK
FRED = fsrc.FRED
NCEI = nsrc.NCEI

VALID_SOURCES = [FRED, NCEI, WBANK]

SOURCE_MAP = {
    FRED: 'St. Louis Fed',
    NCEI: 'National Center for Environmental Information',
    WBANK: 'The World Bank',
}

FORM_FLDS = 'form fields'
FROM_JSON = 'from json'


SOURCE_FUNCS = {
    # it runs out the constructors are what we need for the
    # FROM_JSON func
    FRED: {
        FORM_FLDS: fsrc.get_form_flds,
        FROM_JSON: fsrc.FredSource.__init__,
    },
    NCEI: {
        FORM_FLDS: nsrc.get_form_flds,
        FROM_JSON: nsrc.NceiSource.__init__,
    },
    WBANK: {
        FORM_FLDS: wsrc.get_form_flds,
        FROM_JSON: wsrc.WBankSource.__init__,
    }
}


def get_valid_sources():
    return VALID_SOURCES


def get_source_map():
    return SOURCE_MAP


def get_form_flds(source: str) -> list:
    """
    Get the form fields for `source`.
    """
    if source not in get_valid_sources():
        raise KeyError(f'Invalid form: {source}')
    return SOURCE_FUNCS[source][FORM_FLDS]()


def from_dict(source: str, flds: dict) -> list:
    """
    Create a `source` object from a dict.
    """
    if source not in get_valid_sources():
        raise KeyError(f'Invalid form: {source}')
    return SOURCE_FUNCS[source][FROM_JSON](flds)


def nb_interface():
    """
    This will help us set up an instance from a notebook.
    Could be used from the command line as well.
    """
    print(f'Sources: {get_source_map()}')
    source = input('Please enter the code for your source: ')
    form_flds = ff.form(get_form_flds(source))
    auth_key = form_flds[dsrc.AUTH_KEY]
    del form_flds[dsrc.AUTH_KEY]
    new_src = from_dict(source, form_flds)
    print(new_src)
    y_n = input('If the data source looks OK, press "y".')
    ret = 'Not added.'
    if y_n == 'y':
        ret = new_src.to_db(pass_phrase=auth_key)
    return ret
