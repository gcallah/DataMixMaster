"""
This is our class that describes World Bank's data sources.
"""
from copy import deepcopy

from common.api_consts import (
    BY_COL_NM, CITE, COL_HDR_PATH,
    COLS, CREATOR, DATA_PATH, DOMAIN,
    DROP, KEY_TYPE, NAME, PARAMS, PK_NM,
    RENAME, URL, STRUCT, DICT, LIST, DICT_TYPE, KEY,
    VAL, POS_TYPE, POS, POS_SINGLE, ANY, ALL,
    LEGACY, PATHING_LEGACY,
)
import common.form_filler as ff
import data.domain as dom
import datasource.parse_resp as prsp
import geo_data.country_query as cqry
import datasource.data_source as dsrc
import datasource.sources.json_source as jsrc
import datasource.url_loader as uldr


# A bunch o' constants for WBANK:
WBANK = 'WBANK'
WBANK_COL_HDR_PATH = [
    {STRUCT: LIST, POS_TYPE: POS_SINGLE, POS: 1},
    {STRUCT: LIST, POS_TYPE: ANY},
    {STRUCT: DICT, DICT_TYPE: KEY, POS_TYPE: ALL}
]
WBANK_DATA_PATH = [
    {STRUCT: LIST, POS_TYPE: POS_SINGLE, POS: 1},
    {STRUCT: LIST, POS_TYPE: ALL},
    {STRUCT: DICT, DICT_TYPE: VAL, POS_TYPE: ALL}
]
WBANK_DATA_COL = 'value'
WBANK_BASE_URL = 'https://api.worldbank.org/v2'
WBANK_KEY_TYPE = BY_COL_NM
WBANK_PK_NM = 'date'
WB_LEGACY = {PATHING_LEGACY: False}
COUNTRY_SPEC = 'country'
INDIC_SPEC = 'indicator'
FORMAT = 'format'

BIG_NUM = 1000000

WB_CONST_COLS = {
    'indicator': {DROP: True},
    'country': {DROP: True},
    'countryiso3code': {DROP: True},
    'unit': {DROP: True},
    'obs_status': {DROP: True},
    'decimal': {DROP: True},
}

WB_CONST_PARAMS = {FORMAT: prsp.JSON}


def wb_url_from_parts(country, indic):
    return f'{WBANK_BASE_URL}/{COUNTRY_SPEC}/{country}/{INDIC_SPEC}/{indic}'


# World Bank field names:
COUNTRY = dsrc.COUNTRY
INDICATOR = 'indicator'
DATA_FLD = 'value'


class WBankSource(jsrc.JsonSource):
    """
    Used for data from the World Bank.
    """
    def _defaults(self, flds):
        super()._defaults(flds)
        self.flds[COL_HDR_PATH] = deepcopy(WBANK_COL_HDR_PATH)
        self.flds[DATA_PATH] = deepcopy(WBANK_DATA_PATH)
        self.flds[KEY_TYPE] = WBANK_KEY_TYPE
        self.flds[PK_NM] = WBANK_PK_NM
        self.flds[LEGACY] = deepcopy(WB_LEGACY)
        if self.flds['API_ID'] == 'SGP.NE.EXP.GNFS.CD':
            print(f'{self.flds=}')
        # we want to make sure we don't change WB_CONST_COLS:
        all_cols = deepcopy(WB_CONST_COLS)
        all_cols[DATA_FLD] = {RENAME: flds[NAME],
                              DOMAIN: flds.get(DOMAIN,
                                               dom.DEFAULT)}
        self.flds[COLS] = dsrc.SourceColSet(all_cols)
        self.flds[PARAMS] = WB_CONST_PARAMS

    def _create_loader(self, flds):
        if dsrc.URL not in self.flds:
            self.flds[URL] = wb_url_from_parts(flds[COUNTRY],
                                               flds[INDICATOR])
        self.loader = uldr.UrlLoader(self.flds[URL])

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
                        ff.CHOICES: cqry.get_choices(),
                    },
                    {
                        ff.FLD_NM: CITE,
                        ff.QSTN: 'How should we cite this API',
                        ff.DEFAULT: 'World Bank ESG Dataset',
                    },
                ])

TEST_COUNTRY = cqry.TEST_CNTRY_CODE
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
