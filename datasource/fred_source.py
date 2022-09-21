"""
This is our class that describes FRED data sources.
(FRED is the St. Louis Fed's data site.)
"""
import common.form_filler as ff
import datasource.country_repo as crepo
import datasource.data_source as dsrc
import datasource.json_source as jsrc
from datasource.data_source import NAME, APISUBSET, CREATOR, SourceColSet
from datasource.data_source import API_ID, CITE, COLS, DOMAIN, DOM_DEFAULT
from datasource.data_source import COL_HDR_PATH, COL_HDR_KIND, URL
from datasource.data_source import DATA_PATH, DATA_KIND, API_KEY_FLD
import datasource.primary_key as pk


# A bunch o' constants for FRED:
ANALYZER = 'series_analyzer'
FRED = 'FRED'
LIMIT = 'limit'
FRED_OBSERVATIONS = 'observations'
FRED_COL_HDR_KIND = 'key'
FRED_DATA_KIND = 'value'
FRED_URL = 'https://api.stlouisfed.org/fred/series/observations'
FRED_DATA_COL = 'value'
RT_START = 'realtime_start'
RT_END = 'realtime_end'
SERIES_ID = 'series_id'
FILE_TYPE_FLD = 'file_type'
FILE_TYPE = 'json'
FRED_API_KEY = '26892ccbc0c367e7cbd799c6181ee8d6'
RECORD_LIMIT = 10000  # so we dunna try to fetch tae much data


class FredSource(jsrc.JsonSource):
    """
    Used for data sources from FRED.
    We are a JSON source with a URL mixin.
    """
    def _get_series_id(self, flds):
        if SERIES_ID in flds:
            return flds[SERIES_ID]
        else:
            return flds[dsrc.PARAMS][SERIES_ID]

    def _fred_defaults(self, flds):
        """
        No series id will raise key error.
        """
        self.flds[API_ID] = self._get_series_id(flds)
        self.flds[URL] = FRED_URL
        # COL_HDR_PATH is a list because some APIs require traversing levels:
        self.flds[COL_HDR_PATH] = [FRED_OBSERVATIONS]
        self.flds[COL_HDR_KIND] = FRED_COL_HDR_KIND
        # DATA_PATH is a list because some APIs require traversing levels:
        self.flds[DATA_PATH] = [FRED_OBSERVATIONS]
        self.flds[DATA_KIND] = FRED_DATA_KIND
        self.flds[APISUBSET] = dsrc.DEF_API_SUBSET
        self.flds[pk.PK_NM] = pk.DEF_PK_NM
        self.flds[pk.KEY_TYPE] = pk.BY_COL_NM

    def __init__(self, flds):
        """
        """
        super().__init__(flds)
        self._fred_defaults(flds)
        self.flds[COLS] = SourceColSet({FRED_DATA_COL: {dsrc.RENAME:
                                                        flds[NAME],
                                                        dsrc.DOMAIN:
                                                        flds.get(DOMAIN,
                                                                 DOM_DEFAULT)},
                                        RT_START: {dsrc.DROP: True},
                                        RT_END: {dsrc.DROP: True}})
        self.flds[dsrc.PARAMS] = {SERIES_ID: self.flds[SERIES_ID],
                                  API_KEY_FLD: FRED_API_KEY,
                                  FILE_TYPE_FLD: FILE_TYPE,
                                  LIMIT: RECORD_LIMIT}


FAKE_FRED_ID = 'YEEGADS67'
BAD_FRED_JSON = {
    CREATOR: FRED,
    dsrc.NAME: 'A fine FRED name',
    dsrc.CAT_CODE: dsrc.A_KNOWN_CAT_CODE,
    dsrc.STYPE: dsrc.DAILY,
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
                     ff.QSTN: 'What is the series ID?',
                 },
                 {
                     ff.FLD_NM: CITE,
                     ff.QSTN: 'How should we cite this API?',
                     ff.DEFAULT: 'St. Louis Federal Reserve Economic Data'
                 },
                 {
                     ff.FLD_NM: dsrc.UNITS,
                     ff.QSTN: 'What are the units?',
                 },
                 {
                     ff.FLD_NM: dsrc.COUNTRY,
                     ff.QSTN: 'Do you want to add a country (optional)?',
                     ff.CHOICES: crepo.fetch_countries(),
                     ff.OPT: True,
                     ff.DEFAULT: ''
                 },
                 {
                     ff.FLD_NM: ANALYZER,
                     ff.QSTN: 'Do you want to add a series analyzer (opt.)?',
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
