"""
This is our class that describes World Bank's data sources.
"""
import common.form_filler as ff
import data.apis as api_db
import datasource.parse_resp as prsp
import datasource.domain as dom
import datasource.data_source as dsrc
import datasource.json_source as jsrc
import datasource.url_source as usrc


# A bunch o' constants for WBANK:
WBANK = 'WBANK'
WBANK_COL_HDR_PATH = []
WBANK_COL_HDR_KIND = prsp.SUBSEQ_LIST_DICT_KEYS
WBANK_DATA_PATH = []
WBANK_DATA_KIND = prsp.SUBSEQ_LIST_DICT_VALS
WBANK_DATA_COL = 'value'
WBANK_CITE = ' [World Bank]'
WBANK_BASE_URL = 'https://api.worldbank.org/v2'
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
COUNTRY = 'country'
INDICATOR = 'indicator'


class WBankSource(jsrc.JsonSource, usrc.UrlSource):
    """
    Used for data from the World Bank.
    """
    def _wbank_defaults(self, flds):
        self.flds[dsrc.COL_HDR_PATH] = WBANK_COL_HDR_PATH
        self.flds[dsrc.COL_HDR_KIND] = WBANK_COL_HDR_KIND
        self.flds[dsrc.DATA_PATH] = WBANK_DATA_PATH
        self.flds[dsrc.DATA_KIND] = WBANK_DATA_KIND
        # we want to make sure we don't change WB_CONST_COLS:
        all_cols = dict(WB_CONST_COLS)
        all_cols['value'] = {dsrc.RENAME: flds[dsrc.NAME],
                             dsrc.DOMAIN_TYPE: flds.get(dsrc.DOMAIN,
                                                        dom.DEFAULT)}
        self.flds[dsrc.COLS] = dsrc.SourceColSet(all_cols)
        self.flds[dsrc.PARAMS] = WB_CONST_PARAMS
        self.flds[dsrc.APISUBSET] = {'KouKou': 1, 'SFA': 1, 'Africa': 1}

    def __init__(self, flds):
        """
        Missing COUNTRY or INDICATOR will raise KeyError, if we don't already
        have URL.
        """
        super().__init__(flds)
        # older records did not record COUNTRY and INDICATOR separately from
        # URL:
        if dsrc.URL not in self.flds:
            self.flds[dsrc.URL] = wb_url_from_parts(flds[COUNTRY],
                                                    flds[INDICATOR])
            self.flds[dsrc.API_ID] = flds[COUNTRY] + '.' + flds[INDICATOR]
        usrc.UrlSource.__init__(self, url=self.flds[dsrc.URL])
        self._wbank_defaults(flds)


WBANK_FORM = (usrc.URL_COMMON_FLDS
              + [
                    {
                        ff.FLD_NM: dsrc.CREATOR,
                        ff.DEFAULT: WBANK,
                    },
                    {
                        ff.FLD_NM: INDICATOR,
                        ff.QSTN: 'What is the indicator (data series)?',
                    },
                    {
                        ff.FLD_NM: COUNTRY,
                        ff.QSTN: 'What is the country code?'
                    },
                    {
                        ff.FLD_NM: dsrc.CITE,
                        ff.QSTN: 'How should we cite this API?',
                        ff.DEFAULT: 'World Bank ESG Dataset'
                    },
                ])

TEST_COUNTRY = 'TEST'
TEST_INDICATOR = 'T.E.S.T'
good_wsrc_json = dsrc.GOOD_DSRC_JSON.copy()
good_wsrc_json[COUNTRY] = TEST_COUNTRY
good_wsrc_json[INDICATOR] = TEST_INDICATOR
good_wsrc_json[dsrc.CREATOR] = WBANK
# This bad one is missing the COUNTRY and INDICATOR fields:
bad_wsrc_json = dsrc.GOOD_DSRC_JSON.copy()
bad_wsrc_json[dsrc.CREATOR] = WBANK


def get_form_flds() -> list:
    return WBANK_FORM


def from_db(api_id):
    flds = api_db.fetch_API(api_id)
    print(f'{flds=}')
    return 'What?'


def main():
    new_wsrc = WBankSource(good_wsrc_json)
    print(new_wsrc)


if __name__ == "__main__":
    main()
