"""
This is our class that describes FRED data sources.
(FRED is the St. Louis Fed's data site.)
"""
from copy import deepcopy

from common.api_consts import (
    API_ID, API_KEY_FLD, API_SUBSET, BY_COL_NM, CREATOR,
    CITE, COL_HDR_PATH, COLS,
    DATA_PATH, DEF_PK_NM, DOMAIN, KEY_TYPE,
    NAME, PARAMS, PK_NM, URL, PATHING_LEGACY, STRUCT,
    POS_TYPE, DICT_TYPE, POS, VAL, KEY,
    ALL, POS_SINGLE, ANY, DICT, LIST, LEGACY,
)
import common.form_filler as ff
import geo_data.country_query as cqry
import datasource.data_source as dsrc
import datasource.sources.json_source as jsrc
from datasource.data_source import SourceColSet


# A bunch o' constants for FRED:
ANALYZER = 'series_analyzer'
FRED = 'FRED'
LIMIT = 'limit'
FRED_DATA_PATH = [
    {STRUCT: DICT, DICT_TYPE: VAL, POS_TYPE: POS_SINGLE, POS: 'observations'},
    {STRUCT: LIST, POS_TYPE: ALL},
    {STRUCT: DICT, DICT_TYPE: VAL, POS_TYPE: ALL}
  ]
FRED_COL_HDR_PATH = [
    {STRUCT: DICT, DICT_TYPE: VAL, POS_TYPE: POS_SINGLE, POS: 'observations'},
    {STRUCT: LIST, POS_TYPE: ANY},
    {STRUCT: DICT, DICT_TYPE: KEY, POS_TYPE: ALL}
  ]
FRED_DATA_COL = 'value'
FRED_URL = 'https://api.stlouisfed.org/fred/series/observations'
FRED_LEGACY = {PATHING_LEGACY: False}
RT_START = 'realtime_start'
RT_END = 'realtime_end'
SERIES_ID = 'series_id'
FILE_TYPE_FLD = 'file_type'
FILE_TYPE = 'json'
FRED_API_KEY = '26892ccbc0c367e7cbd799c6181ee8d6'
SERIES_ID_LEN = 20

RECORD_LIMIT = 10000  # so we dunna try to fetch tae much data


class FredSource(jsrc.JsonSource):
    """
    Used for adding data sources from FRED.
    """
    def _get_series_id(self, flds):
        if SERIES_ID in flds:
            return flds[SERIES_ID]
        else:
            return flds[PARAMS][SERIES_ID]

    def _defaults(self, flds):
        super()._defaults(flds)
        self.flds[URL] = FRED_URL
        self.flds[LEGACY] = deepcopy(FRED_LEGACY)
        # COL_HDR_PATH is a list because some APIs require traversing levels:
        self.flds[COL_HDR_PATH] = deepcopy(FRED_COL_HDR_PATH)
        # DATA_PATH is a list because some APIs require traversing levels:
        self.flds[DATA_PATH] = deepcopy(FRED_DATA_PATH)
        self.flds[API_SUBSET] = dsrc.DEF_API_SUBSET
        self.flds[PK_NM] = DEF_PK_NM
        self.flds[KEY_TYPE] = BY_COL_NM

    def __init__(self, flds):
        """
        No series id will raise key error.
        """
        super().__init__(flds)
        # FRED-wide fields:
        self._defaults(flds)
        # API specific fields:
        self.flds[API_ID] = self._get_series_id(flds)
        domain = flds.get(DOMAIN)
        if not domain:
            raise ValueError(f'No domain specified for {self.flds[API_ID]}')
        self.flds[COLS] = (
            SourceColSet({FRED_DATA_COL: {dsrc.RENAME: flds[NAME],
                                          dsrc.DOMAIN: domain},
                          RT_START: {dsrc.DROP: True}, RT_END: {dsrc.DROP:
                                                                True}})
        )
        self.flds[PARAMS] = {SERIES_ID: self.flds[SERIES_ID],
                             API_KEY_FLD: FRED_API_KEY,
                             FILE_TYPE_FLD: FILE_TYPE,
                             LIMIT: RECORD_LIMIT}


FAKE_FRED_ID = 'YEEGADS67'
BAD_FRED_JSON = {
    CREATOR: FRED,
    dsrc.NAME: 'A fine FRED name',
    dsrc.CAT_CODE: 'ANY_CODE',
    dsrc.STYPE: dsrc.DAILY,
    DOMAIN: 'total',
}
GOOD_FRED_JSON = BAD_FRED_JSON.copy()
# Add necessary field:
GOOD_FRED_JSON[SERIES_ID] = FAKE_FRED_ID

FRED_FORM = (dsrc.DSRC_COMMON_FLDS
             +
             [
                 {
                     ff.FLD_NM: CREATOR,
                     ff.DEFAULT: FRED,
                 },
                 {
                     ff.FLD_NM: SERIES_ID,
                     ff.FLD_LEN: SERIES_ID_LEN,
                     ff.QSTN: 'What is the series ID',
                 },
                 {
                     ff.FLD_NM: CITE,
                     ff.FLD_LEN: dsrc.DESCR_LEN,
                     ff.QSTN: 'How should we cite this API',
                     ff.DEFAULT: 'St. Louis Federal Reserve Economic Data'
                 },
                 {
                     ff.FLD_NM: dsrc.COUNTRY,
                     ff.QSTN: 'Do you want to add a country (opt.)',
                     ff.CHOICES: cqry.get_choices(),
                     ff.OPT: True,
                     ff.DEFAULT: ''
                 },
                 {
                     ff.FLD_NM: ANALYZER,
                     ff.QSTN: 'Do you want to add a series analyzer (opt.)',
                     ff.OPT: True,
                     ff.DEFAULT: ''
                 },
             ])


def get_form_flds():
    return FRED_FORM


def main():
    new_fsrc = FredSource(GOOD_FRED_JSON)
    print(new_fsrc)


if __name__ == "__main__":
    main()
