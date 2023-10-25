"""
This is our class that describes Intrinio data sources.
"""
from copy import deepcopy

from common.api_consts import (
    NAME, API_SUBSET, CREATOR, API_ID, CITE, COLS, DOMAIN,
    URL, COL_HDR_PATH, STRUCT, DICT, LIST, ANY, ALL,
    API_KEY_FLD, DATA_PATH, POS_TYPE, POS_SINGLE, KEY, VAL,
    LEGACY, PATHING_LEGACY, POS, DICT_TYPE, PARAMS,
)
import common.form_filler as ff
import datasource.data_source as dsrc
import datasource.sources.json_source as jsrc
from datasource.data_source import SourceColSet, DOM_DEFAULT


# A bunch o' constants for Intrinio:
INTRIN = 'Intrinio'
PAGE_SIZE = 'page_size'
NUM_RECS = 1000
TICKER = 'ticker'
INTRIN_API_KEY = 'Ojg3NWE2OTRjNDI3YzQ5MmM3NzE5MDVjMzE1ZTJjODhj'
BASE_URL = 'https://api-v2.intrinio.com/companies/'
HISTORICAL_URL = 'historical_data/close_price'
INTRIN_DATA_COL = 'value'
CLOSE_PRICE_TEXT = ' closing price'
COMPANY_NAME = 'company_name'
INTRIN_HDR_PATH = [
    {STRUCT: DICT,
     DICT_TYPE: VAL,
     POS_TYPE: POS_SINGLE,
     POS: 'historical_data'},
    {STRUCT: LIST, POS_TYPE: ANY},
    {STRUCT: DICT, DICT_TYPE: KEY, POS_TYPE: ALL},
]
INTRIN_DATA_PATH = [
    {STRUCT: DICT,
     DICT_TYPE: VAL,
     POS_TYPE: POS_SINGLE,
     POS: 'historical_data'},
    {STRUCT: LIST, POS_TYPE: ALL},
    {STRUCT: DICT, DICT_TYPE: VAL, POS_TYPE: ALL},
]
INTRIN_LEGACY = {PATHING_LEGACY: False}


class IntrinSource(jsrc.JsonSource):
    """
    Used for data sources from Intrinio.
    We are a JSON source with a URL mixin.
    """
    def _construct_url(self, ticker):
        return BASE_URL + ticker + '/' + HISTORICAL_URL

    def _get_name(self, company_name):
        return company_name + CLOSE_PRICE_TEXT

    def _defaults(self, flds):
        self.flds[API_SUBSET] = dsrc.DEF_API_SUBSET
        self.flds[CITE] = INTRIN
        self.flds[PARAMS] = {API_KEY_FLD: INTRIN_API_KEY,
                             PAGE_SIZE: NUM_RECS}
        # COL_HDR_PATH is a list because some APIs require traversing levels:
        self.flds[COL_HDR_PATH] = deepcopy(INTRIN_HDR_PATH)
        # DATA_PATH is a list because some APIs require traversing levels:
        self.flds[DATA_PATH] = deepcopy(INTRIN_DATA_PATH)

        self.flds[LEGACY] = deepcopy(INTRIN_LEGACY)

    def __init__(self, flds):
        """
        """
        super().__init__(flds)
        self.flds[API_ID] = INTRIN + flds[TICKER]
        self.flds[TICKER] = flds[TICKER]
        self.flds[COMPANY_NAME] = flds[COMPANY_NAME]
        self.flds[NAME] = flds[NAME]
        self.flds[URL] = self._construct_url(flds[TICKER])
        fld_name = self._get_name(flds[COMPANY_NAME])
        self.flds[COLS] = deepcopy(SourceColSet(
            {INTRIN_DATA_COL: {dsrc.RENAME: fld_name,
                               dsrc.DOMAIN:
                               flds.get(DOMAIN, DOM_DEFAULT)}, }))


FAKE_INTRIN_TICKER = 'YEEGADS67'
BAD_INTRIN_JSON = {
    CREATOR: INTRIN,
    dsrc.NAME: 'A fine INTRIN name',
    dsrc.CAT_CODE: 'ANY_CODE',
    dsrc.STYPE: dsrc.DAILY,
    COMPANY_NAME: 'Gadzooks!'
}
GOOD_INTRIN_JSON = BAD_INTRIN_JSON.copy()
# Add necessary field:
GOOD_INTRIN_JSON[TICKER] = FAKE_INTRIN_TICKER

INTRIN_FORM = (dsrc.DSRC_COMMON_FLDS
               +
               [
                   {
                       ff.FLD_NM: CREATOR,
                       ff.DEFAULT: INTRIN,
                   },
                   {
                       ff.FLD_NM: TICKER,
                       ff.QSTN: 'What is the stock ticker you want to add',
                   },
                   {
                       ff.FLD_NM: COMPANY_NAME,
                       ff.QSTN: 'What is the name of the company',
                   },
               ])


def get_form_flds():
    return INTRIN_FORM


def main():
    new_isrc = IntrinSource(GOOD_INTRIN_JSON)
    print(new_isrc)


if __name__ == "__main__":
    main()
