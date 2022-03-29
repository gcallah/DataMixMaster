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
import datasource.url_source as usrc
import datasource.json_source as jsrc
from datasource.data_source import NAME, CAT_CODE, STYPE, CREATOR
from datasource.data_source import CITE, DESCR, DOMAIN, AUTH_KEY


# A bunch o' constants for FRED:
API_KEY_FLD = usrc.API_KEY_FLD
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


class FredSource(jsrc.JsonSource, usrc.UrlSource):
    """
    Used for data sources from FRED.
    We are a JSON source with a URL mixin.
    """
    def __init__(self, name, cat_code, stype, series_id,  # noqa CFQ002
                 domain=dsrc.DOM_DEFAULT, **kwargs):
        """
        Let's explicitly name (and require if no default) required
        fields, and use **kwargs for the rest.
        """
        super().__init__(name, cat_code, stype, **kwargs)
        usrc.UrlSource.__init__(self, url=FRED_URL, **kwargs)
        self.API_ID = series_id
        self.series_id = series_id
        # this is a list because some APIs require traversing levels:
        self.col_hdr_path = [FRED_OBSERVATIONS]
        self.col_hdr_kind = FRED_COL_HDR_KIND
        # this is a list because some APIs require traversing levels:
        self.data_path = [FRED_OBSERVATIONS]
        self.data_kind = FRED_DATA_KIND
        self.params = None
        self.APIsubset = dsrc.DEF_API_SUBSET
        self.cols = dsrc.SourceColSet({FRED_DATA_COL: {dsrc.RENAME: name,
                                                       dsrc.DOMAIN: domain},
                                       RT_START: {dsrc.DROP: True},
                                       RT_END: {dsrc.DROP: True}})
        self.params = {SERIES_ID: series_id, API_KEY_FLD: FRED_API_KEY,
                       FILE_TYPE_FLD: FILE_TYPE}


FRED_FORM = [
    {
        ff.FLD_NM: CREATOR,
        ff.DEFAULT: FRED,
    },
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
                      descr=flds[DESCR],
                      creator=flds[CREATOR])


def main():
    # must re-think!
    return 0


if __name__ == "__main__":
    main()
