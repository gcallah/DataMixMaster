"""
This is our class that describes FRED data sources.
(FRED is the St. Louis Fed's data site.)
"""
from copy import deepcopy

from common.api_consts import (
    ALL,
    ANY,
    API_ID,
    API_KEY_FLD,
    API_SUBSET,
    BY_COL_NM,
    CREATOR,
    COL_HDR_PATH,
    DATA_COL,
    DATA_COL_LEGACY,
    DATA_PATH,
    DEF_PK_NM,
    DICT,
    DICT_TYPE,
    DOMAIN,
    KEY,
    KEY_TYPE,
    LEGACY,
    LIST,
    PARAMS,
    PATHING_LEGACY,
    PK_NM,
    POS,
    POS_SINGLE,
    POS_TYPE,
    STRUCT,
    URL,
    VAL,
)

import datasource.data_source as dsrc
import datasource.sources.json_source as jsrc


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
FRED_LEGACY = {PATHING_LEGACY: False, DATA_COL_LEGACY: False}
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

    def get_flds_to_remove(self):
        # return [URL, LEGACY, COL_HDR_PATH, DATA_PATH]
        return []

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

    def _init_cols(self, flds, **kwargs):
        self.flds[DATA_COL] = FRED_DATA_COL

    def _dsrc_specific(self, flds):
        # API specific fields:
        self.flds[API_ID] = self._get_series_id(flds)
        self.flds[PARAMS] = {SERIES_ID: self.flds[SERIES_ID],
                             API_KEY_FLD: FRED_API_KEY,
                             FILE_TYPE_FLD: FILE_TYPE,
                             LIMIT: RECORD_LIMIT}

    def __init__(self, flds):
        """
        No series id will raise key error.
        """
        super().__init__(flds)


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


def main():
    new_fsrc = FredSource(GOOD_FRED_JSON)
    print(new_fsrc)


if __name__ == "__main__":
    main()
