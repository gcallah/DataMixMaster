"""
This is our class that describes World Bank's data sources.
"""
from common.api_consts import (
    CITE, COL_HDR_PATH, COL_HDR_KIND, CREATOR,
    DATA_PATH, DATA_KIND
)
import common.form_filler as ff
import data.domain as dom
import datasource.parse_resp as prsp
import datasource.country as cnt
import datasource.data_repos.country_repo as crepo
import datasource.data_source as dsrc
import datasource.sources.json_source as jsrc
import datasource.url_loader as uldr


# A bunch o' constants for WBANK:
WBANK = 'WBANK'
WBANK_COL_HDR_PATH = []
WBANK_COL_HDR_KIND = prsp.SUBSEQ_LIST_DICT_KEYS
WBANK_DATA_PATH = []
WBANK_DATA_KIND = prsp.SUBSEQ_LIST_DICT_VALS
WBANK_DATA_COL = 'value'
WBANK_BASE_URL = 'https://api.worldbank.org/v2'
WBANK_KEY_TYPE = dsrc.BY_NAME
WBANK_PK_NM = 'date'
COUNTRY_SPEC = 'country'
INDIC_SPEC = 'indicator'
FORMAT = 'format'

BIG_NUM = 1000000

WB_CONST_COLS = {
    'indicator': {dsrc.DROP: True},
    'country': {dsrc.DROP: True},
    'countryiso3code': {dsrc.DROP: True},
    'unit': {dsrc.DROP: True},
    'obs_status': {dsrc.DROP: True},
    'decimal': {dsrc.DROP: True},
}

WB_CONST_PARAMS = {FORMAT: prsp.JSON}


def wb_url_from_parts(country, indic):
    return f'{WBANK_BASE_URL}/{COUNTRY_SPEC}/{country}/{INDIC_SPEC}/{indic}'


# World Bank field names:
COUNTRY = dsrc.COUNTRY
INDICATOR = 'indicator'


class WBankSource(jsrc.JsonSource):
    """
    Used for data from the World Bank.
    """
    def _defaults(self, flds):
        super()._defaults(flds)
        self.flds[COL_HDR_PATH] = WBANK_COL_HDR_PATH
        self.flds[COL_HDR_KIND] = WBANK_COL_HDR_KIND
        self.flds[DATA_PATH] = WBANK_DATA_PATH
        self.flds[DATA_KIND] = WBANK_DATA_KIND
        self.flds[dsrc.KEY_TYPE] = WBANK_KEY_TYPE
        self.flds[dsrc.PK_NM] = WBANK_PK_NM
        # we want to make sure we don't change WB_CONST_COLS:
        all_cols = dict(WB_CONST_COLS)
        all_cols['value'] = {dsrc.RENAME: flds[dsrc.NAME],
                             dsrc.DOMAIN: flds.get(dsrc.DOMAIN,
                                                   dom.DEFAULT)}
        self.flds[dsrc.COLS] = dsrc.SourceColSet(all_cols)
        self.flds[dsrc.PARAMS] = WB_CONST_PARAMS

    def _create_loader(self, flds):
        if dsrc.URL not in self.flds:
            self.flds[dsrc.URL] = wb_url_from_parts(flds[COUNTRY],
                                                    flds[INDICATOR])
        self.loader = uldr.UrlLoader(self.flds[dsrc.URL])

    def __init__(self, flds):
        """
        Missing COUNTRY or INDICATOR will raise KeyError, if we don't already
        have URL.
        """
        self.flds = flds  # must init these before the next line!
        if not flds.get(dsrc.API_ID, None):
            self.flds[dsrc.API_ID] = flds[COUNTRY] + '.' + flds[INDICATOR]
        super().__init__(flds)


WBANK_FORM = (dsrc.DSRC_COMMON_FLDS
              + [
                    {
                        ff.FLD_NM: CREATOR,
                        ff.DEFAULT: WBANK,
                    },
                    {
                        ff.FLD_NM: INDICATOR,
                        ff.QSTN: 'What is the indicator (data series)',
                    },
                    {
                        ff.FLD_NM: COUNTRY,
                        ff.QSTN: 'What is the country',
                        ff.CHOICES: crepo.fetch_countries(),
                    },
                    {
                        ff.FLD_NM: CITE,
                        ff.QSTN: 'How should we cite this API',
                        ff.DEFAULT: 'World Bank ESG Dataset',
                    },
                ])

TEST_COUNTRY = cnt.A_GOOD_COUNTRY
TEST_INDICATOR = 'T.E.S.T'
good_wsrc_json = dsrc.GOOD_DSRC_JSON.copy()
good_wsrc_json[COUNTRY] = TEST_COUNTRY
good_wsrc_json[INDICATOR] = TEST_INDICATOR
good_wsrc_json[CREATOR] = WBANK
# This bad one is missing the COUNTRY and INDICATOR fields:
bad_wsrc_json = dsrc.GOOD_DSRC_JSON.copy()
bad_wsrc_json[CREATOR] = WBANK


def get_form_flds() -> list:
    return WBANK_FORM


def main():
    new_wsrc = WBankSource(good_wsrc_json)
    print(new_wsrc)


if __name__ == "__main__":
    main()
