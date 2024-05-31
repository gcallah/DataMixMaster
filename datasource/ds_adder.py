
"""
This module supports adders outside this package adding APIs.
"""

import backendcore.data.form_filler as ff

import datasource.data_source as dsrc
import datasource.sources.csv_file as cfsrc
import datasource.sources.csv_url as cusrc
import datasource.sources.fred_source as fsrc
import datasource.sources.fred_form as fform
import datasource.sources.intrinio_source as isrc
import datasource.sources.ncei_source as nsrc
import datasource.sources.statcan_source as scsrc
import datasource.sources.wbank_source as wsrc


WBANK = wsrc.WBANK
FRED = fsrc.FRED
NCEI = nsrc.NCEI
STATCAN = scsrc.STATCAN
INTRIN = isrc.INTRIN
CSVFILE = cfsrc.CSVFILE
CSVURL = cusrc.CSVURL

SOURCE_MAP = {
    CSVFILE: 'Upload a CSV file',
    INTRIN: 'Intrinio',
    NCEI: 'National Center for Environmental Information',
    CSVURL: 'Fetch CSV from a URL',
    WBANK: 'The World Bank',
    FRED: 'St. Louis Fed',
    STATCAN: 'Statistics Canada',
}

FORM_FLDS = 'form fields'
FROM_JSON = 'from json'

PASS_PHRASE = dsrc.PASS_PHRASE

SOURCE_FUNCS = {
    FRED: {
        FORM_FLDS: fform.get_form_flds,
        FROM_JSON: fsrc.FredSource.from_json,
    },
    INTRIN: {
        FORM_FLDS: isrc.get_form_flds,
        FROM_JSON: isrc.IntrinSource.from_json,
    },
    NCEI: {
        FORM_FLDS: nsrc.get_form_flds,
        FROM_JSON: nsrc.NceiSource.from_json,
    },
    WBANK: {
        FORM_FLDS: wsrc.get_form_flds,
        FROM_JSON: wsrc.WBankSource.from_json,
    },
    CSVFILE: {
        FORM_FLDS: cfsrc.get_form_flds,
        FROM_JSON: cfsrc.CsvFileSource.from_json,
    },
    CSVURL: {
        FORM_FLDS: cusrc.get_form_flds,
        FROM_JSON: cusrc.CsvUrlSource.from_json,
    },
    STATCAN: {
        FORM_FLDS: scsrc.get_form_flds,
        FROM_JSON: scsrc.StatCanSource.from_json,
    },
}


def get_valid_sources():
    return list(SOURCE_MAP.keys())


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


def extract_pass_phrase(form_flds):
    pass_phrase = form_flds[PASS_PHRASE]
    del form_flds[PASS_PHRASE]
    return pass_phrase


def nb_interface():  # pragma: no cover
    """
    This will help us set up an instance from a notebook.
    Could be used from the command line as well.
    We don't need to test this, as it is a little-used capability,
    and difficult to test!
    """
    print(f'Sources: {get_source_map()}')
    source = input('Please enter the code for your source: ')
    form_flds = ff.form(get_form_flds(source))
    for fld in form_flds:
        if isinstance(form_flds[fld], str):
            # allow newlines in input:
            form_flds[fld] = form_flds[fld].replace('\\n', '\n')
    auth_key = extract_pass_phrase(form_flds)
    new_dsrc = from_dict(source, form_flds)
    print(new_dsrc)
    y_n = input('If the data source looks OK, press "y".')
    ret = 'Not added.'
    if y_n == 'y':
        ret = new_dsrc.to_db(pass_phrase=auth_key)
    return ret
