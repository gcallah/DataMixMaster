"""
This is our class that describes World Bank's data sources.
"""
import random

import common.form_filler as ff
import data.cats as cats
import datasource.domain as dom
import datasource.stype as styp
import datasource.parse_resp as prsp
import datasource.data_source as dsrc
import datasource.api_source as asrc
from datasource.data_source import NAME, CAT_CODE, STYPE
from datasource.data_source import CITE, DESCR, DOMAIN, AUTH_KEY


# A bunch o' constants for WBANK:
NO_PERMISSION = asrc.NO_PERMISSION
WBANK = 'World Bank'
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


def gen_api_id():
    """
    Just getting a nice unique ID starting with 'WB'.
    """
    suffix = random.randint(0, BIG_NUM) + BIG_NUM
    return 'WB' + str(suffix)


class WBankSource(asrc.ApiSource):
    """
    Used for data sources from WBANK.
    """
    def __init__(self, name, cat_code, stype, url,  # noqa CFQ002
                 domain=dsrc.DOM_DEFAULT, cite='', descr='',
                 api_id=None, **kwargs):
        """
        Let's explicitly name (and require if no default) required
        fields, and use **kwargs for the rest.
        """
        name = name + WBANK_CITE
        super().__init__(name=name, cat_code=cat_code, stype=stype,
                         url=url, **kwargs)
        if api_id is None:
            self.API_ID = gen_api_id()
        else:
            self.API_ID = api_id
        self.col_hdr_path = WBANK_COL_HDR_PATH
        self.col_hdr_kind = WBANK_COL_HDR_KIND
        self.data_path = WBANK_DATA_PATH
        self.data_kind = WBANK_DATA_KIND
        # we want to make sure we don't change WB_CONST_COLS:
        all_cols = dict(WB_CONST_COLS)
        all_cols['value'] = {dsrc.RENAME: self.name, dsrc.DOMAIN: domain}
        self.cols = dsrc.SourceColSet(all_cols)
        self.params = WB_CONST_PARAMS
        self.cite = cite
        self.descr = descr
        self.APIsubset = {'KouKou': 1, 'SFA': 1, 'Africa': 1}


# World Bank field names:
COUNTRY = 'country'
INDICATOR = 'indicator'

WBANK_FLDS = [NAME, CAT_CODE, STYPE, COUNTRY,
              INDICATOR, CITE, DESCR, DOMAIN,
              AUTH_KEY]


def get_flds():
    return WBANK_FLDS


WBANK_FORM = [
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
        ff.FLD_NM: COUNTRY,
        ff.QSTN: 'What country code?'
    },
    {
        ff.FLD_NM: INDICATOR,
        ff.QSTN: 'What is the indicator (data series)?',
    },
    {
        ff.FLD_NM: CITE,
        ff.QSTN: 'How should we cite this API?',
        ff.DEFAULT: 'World Bank ESG Dataset'
    },
    {
        ff.FLD_NM: DESCR,
        ff.QSTN: 'Do you want to provide more description?',
        ff.OPT: True,
    },
    {
        ff.FLD_NM: DOMAIN,
        ff.QSTN: 'Enter a domain:',
        ff.CHOICES: dom.get_valid_domains(),
        ff.DEFAULT: dsrc.DOM_DEFAULT,
    },
    {
        ff.FLD_NM: AUTH_KEY,
        ff.QSTN: 'Enter your authorization key:',
    },
]


def get_form_flds() -> list:
    return WBANK_FORM


def from_dict(flds):
    country = flds[COUNTRY]
    indic = flds[INDICATOR]
    url = wb_url_from_parts(country, indic)
    return WBankSource(flds[NAME],
                       flds[CAT_CODE],
                       flds[STYPE],
                       url,
                       domain=flds[DOMAIN],
                       cite=flds[CITE],
                       descr=flds[DESCR],
                       api_id=f"{country}.{indic}")


def nb_interface():
    """
    This will help us set up an instance from a notebook.
    Could be used from the command line as well.
    """
    form_flds = ff.form(WBANK_FORM)
    new_wbank = from_dict(form_flds)
    print(new_wbank)
    y_n = input('If the data source looks OK, press "y".')
    ret = 0
    if y_n == 'y':
        print(f'{form_flds[AUTH_KEY]=}')
        ret = new_wbank.to_db(pass_phrase=form_flds[AUTH_KEY])
    return ret


def main():
    wbank_src = nb_interface()
    print(wbank_src)


if __name__ == "__main__":
    main()
