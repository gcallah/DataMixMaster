"""
This is our class that describes Intrinio data sources.
"""
import common.form_filler as ff
import datasource.data_source as dsrc
import datasource.json_source as jsrc
from datasource.data_source import NAME, APISUBSET, CREATOR, SourceColSet
from datasource.data_source import API_ID, CITE, COLS, DOMAIN, DOM_DEFAULT
from datasource.data_source import URL
from datasource.data_source import API_KEY_FLD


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


class IntrinSource(jsrc.JsonSource):
    """
    Used for data sources from Intrinio.
    We are a JSON source with a URL mixin.
    """
    def _construct_url(self, ticker):
        return BASE_URL + ticker + '/' + HISTORICAL_URL

    def _get_name(self, ticker):
        return ticker + CLOSE_PRICE_TEXT

    def __init__(self, flds):
        """
        """
        super().__init__(flds)
        self.flds[APISUBSET] = dsrc.DEF_API_SUBSET
        self.flds[API_ID] = INTRIN + flds[TICKER]
        self.flds[TICKER] = flds[TICKER]
        name = self._get_name(flds[TICKER])
        self.flds[NAME] = name
        self.flds[CITE] = INTRIN
        self.flds[URL] = self._construct_url(flds[TICKER])
        self.flds[COLS] = SourceColSet(
            {INTRIN_DATA_COL: {dsrc.RENAME: name,
                               dsrc.DOMAIN:
                               flds.get(DOMAIN, DOM_DEFAULT)}, })
        self.flds[dsrc.PARAMS] = {API_KEY_FLD: INTRIN_API_KEY,
                                  PAGE_SIZE: NUM_RECS}


FAKE_INTRIN_TICKER = 'YEEGADS67'
BAD_INTRIN_JSON = {
    CREATOR: INTRIN,
    dsrc.NAME: 'A fine INTRIN name',
    dsrc.CAT_CODE: dsrc.A_KNOWN_CAT_CODE,
    dsrc.STYPE: dsrc.DAILY,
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
                       ff.QSTN: 'What is the stock ticker you want to add?',
                   },
               ])


def get_form_flds():
    return INTRIN_FORM


def main():
    new_isrc = IntrinSource(GOOD_INTRIN_JSON)
    print(new_isrc)


if __name__ == "__main__":
    main()
