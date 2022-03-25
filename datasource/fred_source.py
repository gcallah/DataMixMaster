"""
This is our class that describes FRED data sources.
(FRED is the St. Louis Fed's data site.)
"""
import os

import common.form_filler as ff
import data.cats as cats
import datasource.domain as dom
import datasource.stype as styp
import datasource.data_source as dsrc
import datasource.api_source as asrc
from datasource.data_source import NAME, CAT_CODE, STYPE
from datasource.data_source import CITE, DESCR, DOMAIN, AUTH_KEY


# A bunch o' constants for FRED:
API_KEY_FLD = asrc.API_KEY_FLD
FRED = 'FRED'
FRED_OBSERVATIONS = 'observations'
FRED_COL_HDR_KIND = 'key'
FRED_DATA_KIND = 'value'
FRED_URL = 'https://api.stlouisfed.org/fred/series/observations'
FRED_DATA_COL = 'value'
RT_START = 'realtime_start'
RT_END = 'realtime_end'
SERIES_ID = 'series_id'
FRED_API_KEY = os.getenv('FAK', None)
FILE_TYPE_FLD = 'file_type'
FILE_TYPE = 'json'
FRED_CITE = '[FRED]'


class FredSource(asrc.ApiSource):
    """
    Used for data sources from FRED.
    """
    def __init__(self, name, cat_code, stype, series_id,  # noqa CFQ002
                 domain=dsrc.DOM_DEFAULT, cite='', descr='', **kwargs):
        """
        Let's explicitly name (and require if no default) required
        fields, and use **kwargs for the rest.
        """
        super().__init__(name, cat_code, stype, url=FRED_URL, **kwargs)
        self.API_ID = series_id
        self.series_id = series_id
        # this is a list because some APIs require traversing levels:
        self.col_hdr_path = [FRED_OBSERVATIONS]
        self.col_hdr_kind = FRED_COL_HDR_KIND
        # this is a list because some APIs require traversing levels:
        self.data_path = [FRED_OBSERVATIONS]
        self.data_kind = FRED_DATA_KIND
        self.params = None
        self.cite = cite
        self.descr = descr
        self.APIsubset = asrc.DEF_API_SUBSET
        self.cols = dsrc.SourceColSet({FRED_DATA_COL: {dsrc.RENAME: name,
                                                       dsrc.DOMAIN: domain},
                                       RT_START: {dsrc.DROP: True},
                                       RT_END: {dsrc.DROP: True}})
        self.params = {SERIES_ID: series_id, API_KEY_FLD: FRED_API_KEY,
                       FILE_TYPE_FLD: FILE_TYPE}


FRED_FORM = [
    {
        ff.FLD_NM: NAME,
        ff.QSTN: 'What is the name of this API?'
    },
    {
        ff.FLD_NM: CAT_CODE,
        ff.QSTN: 'What category does this fall under?',
        ff.CHOICES: cats.fetch_cats()
    },
    {
        ff.FLD_NM: STYPE,
        ff.QSTN: 'What is its time period?',
        ff.CHOICES: styp.get_valid_stypes()
    },
    {
        ff.FLD_NM: DOMAIN,
        ff.QSTN: 'Enter a domain:',
        ff.CHOICES: dom.get_valid_domains(),
        ff.DEFAULT: dsrc.DOM_DEFAULT,
    },
    {
        ff.FLD_NM: SERIES_ID,
        ff.QSTN: 'What is the series ID?',
    },
    {
        ff.FLD_NM: CITE,
        ff.QSTN: 'How should we cite this API?',
        ff.DEFAULT: 'St. Louis Federal Reserve Economic Data'
    },
    {
        ff.FLD_NM: DESCR,
        ff.QSTN: 'Do you want to provide more description?',
        ff.OPT: True,
    },
    {
        ff.FLD_NM: AUTH_KEY,
        ff.QSTN: 'Enter your authorization key:',
    },
]


def get_form_flds():
    return FRED_FORM


def from_dict(flds):
    return FredSource(flds[NAME],
                      flds[CAT_CODE],
                      flds[STYPE],
                      flds[SERIES_ID],
                      domain=flds[DOMAIN],
                      cite=flds[CITE],
                      descr=flds[DESCR])


def nb_interface():
    """
    This will help us set up an instance from a notebook.
    Could be used from the command line as well.
    """
    flds = ff.form(FRED_FORM)
    print(f'{flds=}')
    new_fred = from_dict(flds)
    print(new_fred)
    y_n = input('If the data source looks OK, press "y".')
    if y_n == 'y':
        ret = new_fred.to_db(pass_phrase=flds[AUTH_KEY])
        print(f'Return of insert: {ret=}')


def main():
    fred_src = nb_interface()
    print(fred_src)


if __name__ == "__main__":
    main()
