"""
This is our class that describes World Bank's data sources.
"""
import random

import data.apis as apis
import data.cats as cats
import datasource.domain as dom
import datasource.stype as styp
import datasource.parse_resp as prsp
import datasource.data_source as dsrc
import datasource.api_source as asrc


# A bunch o' constants for WBANK:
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

    def to_db(self):
        return apis.create_api(self.to_json())


FLD_NM = 'fld_nm'
QSTN = 'question'
OPT = 'optional'
CHOICES = 'choices'
DEFAULT = 'default'

WBANK_FORM = [
    {
        FLD_NM: 'name',
        QSTN: 'What is the name of this API?'
    },
    {
        FLD_NM: 'cat_code',
        QSTN: 'What category does this fall under?',
        CHOICES: cats.fetch_cats()
    },
    {
        FLD_NM: 'stype',
        QSTN: 'What is its time period?',
        CHOICES: styp.get_valid_stypes()
    },
    {
        FLD_NM: 'country',
        QSTN: 'What country?'
    },
    {
        FLD_NM: 'indicator',
        QSTN: 'What is the indicator (data series)?',
    },
    {
        FLD_NM: 'cite',
        QSTN: 'How should we cite this API?',
        DEFAULT: 'World Bank ESG Dataset'
    },
    {
        FLD_NM: 'descr',
        QSTN: 'Do you want to provide more description?',
        OPT: True,
    },
    {
        FLD_NM: 'domain',
        QSTN: 'Enter a domain:',
        CHOICES: dom.get_valid_domains(),
        OPT: True,
    },
]


def get_form_flds():
    return WBANK_FORM


def nb_interface():
    """
    This will help us set up an instance from a notebook.
    Could be used from the command line as well.
    """
    print('For optional fields just hit Enter if you do not want a value.')
    print('For fields with a default just hit Enter if you want the default.')
    domain = dsrc.DOM_DEFAULT
    fld_vals = {}
    for fld in WBANK_FORM:
        opt = ''
        dflt = ''
        if CHOICES in fld:
            print(f'Options: {fld[CHOICES]}')
        if OPT in fld:
            opt = '(OPTIONAL) '
        if DEFAULT in fld:
            dflt = f'(DEFAULT: {fld["default"]}) '
        fld_vals[fld[FLD_NM]] = input(f'{dflt}{opt}{fld[QSTN]} ')
        # See if we should fill in default val:
        if DEFAULT in fld and not fld_vals[fld[FLD_NM]]:
            fld_vals[fld[FLD_NM]] = fld["default"]

    country = fld_vals['country']
    indic = fld_vals['indicator']
    url = wb_url_from_parts(country, indic)
    if fld_vals['domain']:
        domain = fld_vals['domain']
    new_wbank = WBankSource(fld_vals['name'],
                            fld_vals['cat_code'],
                            fld_vals['stype'],
                            url,
                            domain=domain,
                            cite=fld_vals['cite'],
                            descr=fld_vals['descr'],
                            api_id=f"{country}.{indic}")
    print(new_wbank)
    y_n = input('If the data source looks OK, press "y".')
    ret = 0
    if y_n == 'y':
        ret = new_wbank.to_db()
    return ret


def main():
    wbank_src = nb_interface()
    print(wbank_src)


if __name__ == "__main__":
    main()
