"""
This is our class that describes Intrinio data sources.
"""
import common.form_filler as ff
import datasource.data_source as dsrc
import datasource.sources.json_source as jsrc
from datasource.data_source import NAME, APISUBSET, CREATOR, SourceColSet
from datasource.data_source import API_ID, CITE, COLS, DOMAIN, DOM_DEFAULT
from datasource.data_source import URL, COL_HDR_PATH, DATA_PATH, DATA_KIND
from datasource.data_source import API_KEY_FLD, COL_HDR_KIND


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
INTRIN_PATH = 'historical_data'
INTRIN_COL_HDR_KIND = 'key'
INTRIN_DATA_KIND = 'value'


class IntrinSource(jsrc.JsonSource):
    """
    Used for data sources from Intrinio.
    We are a JSON source with a URL mixin.
    """
    def _construct_url(self, ticker):
        return BASE_URL + ticker + '/' + HISTORICAL_URL

    def _get_name(self, company_name):
        return company_name + CLOSE_PRICE_TEXT

    def _get_defaults(self, flds):
        self.flds[APISUBSET] = dsrc.DEF_API_SUBSET
        self.flds[CITE] = INTRIN
        self.flds[dsrc.PARAMS] = {API_KEY_FLD: INTRIN_API_KEY,
                                  PAGE_SIZE: NUM_RECS}
        # COL_HDR_PATH is a list because some APIs require traversing levels:
        self.flds[COL_HDR_PATH] = [INTRIN_PATH]
        self.flds[COL_HDR_KIND] = INTRIN_COL_HDR_KIND
        # DATA_PATH is a list because some APIs require traversing levels:
        self.flds[DATA_PATH] = [INTRIN_PATH]
        self.flds[DATA_KIND] = INTRIN_DATA_KIND

    def __init__(self, flds):
        """
        """
        super().__init__(flds)
        self._get_defaults(flds)
        self.flds[API_ID] = INTRIN + flds[TICKER]
        self.flds[TICKER] = flds[TICKER]
        self.flds[COMPANY_NAME] = flds[COMPANY_NAME]
        self.flds[NAME] = flds[NAME]
        self.flds[URL] = self._construct_url(flds[TICKER])
        fld_name = self._get_name(flds[COMPANY_NAME])
        self.flds[COLS] = SourceColSet(
            {INTRIN_DATA_COL: {dsrc.RENAME: fld_name,
                               dsrc.DOMAIN:
                               flds.get(DOMAIN, DOM_DEFAULT)}, })


FAKE_INTRIN_TICKER = 'YEEGADS67'
BAD_INTRIN_JSON = {
    CREATOR: INTRIN,
    dsrc.NAME: 'A fine INTRIN name',
    dsrc.CAT_CODE: dsrc.A_KNOWN_CAT_CODE,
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
