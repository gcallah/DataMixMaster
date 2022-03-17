"""
This is our class that describes World Bank's data sources.
"""
import os
import random

import data.apis as apis
# import datasource.domain as dom
import datasource.stype as styp
import datasource.data_source as dsrc
import datasource.api_source as asrc


# A bunch o' constants for WBANK:
API_KEY_FLD = asrc.API_KEY_FLD
WBANK = 'World Bank'
WBANK_COL_HDR_PATH = []
WBANK_COL_HDR_KIND = 'key'
WBANK_DATA_KIND = 'value'
WBANK_DATA_PATH = []
WBANK_URL = 'https://api.stlouisfed.org/wbank/series/observations'
WBANK_DATA_COL = 'value'
WBANK_API_KEY = os.getenv('FAK', None)
WBANK_CITE = '[WBANK]'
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

WB_CONST_PARAMS = {FORMAT: 'json'}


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
                 domain=dsrc.DOM_DEFAULT, cite='', descr='', **kwargs):
        """
        Let's explicitly name (and require if no default) required
        fields, and use **kwargs for the rest.
        """
        super().__init__(name, cat_code, stype, url=WBANK_URL, **kwargs)
        self.API_ID = gen_api_id()
        self.col_hdr_path = WBANK_COL_HDR_PATH
        self.col_hdr_kind = WBANK_COL_HDR_KIND
        self.data_path = WBANK_DATA_PATH
        self.data_kind = WBANK_DATA_KIND
        self.domain = domain
        # we want to make sure we don't change WB_CONST_COLS:
        all_cols = dict(WB_CONST_COLS)
        all_cols['value'] = {dsrc.RENAME: self.name, dsrc.DOMAIN: self.domain}
        self.cols = dsrc.SourceColSet(all_cols)
        self.params = WB_CONST_PARAMS
        self.cite = cite
        self.descr = descr
        self.APIsubset = asrc.DEF_API_SUBSET

    def to_db(self):
        return apis.create_api(self.to_json())


def nb_interface():
    """
    This will help us set up an instance from a notebook.
    Could be used from the command line as well.
    """
    print('For optional fields just hit Enter if you do not want a value.')
    name = input('What is the name of this API? ')
    cat_code = input('What is the cat_code? (consult list of valid codes) ')
    stype = input(f'What is the stype? (valid: {styp.get_valid_stypes()}) ')
    url = input('What is the URL?')
    cite = input('How should we cite this API? ')
    descr = input('Can you provide a richer description of this API? ')
    domain = 'default'  # placeholder!
    new_wbank = WBankSource(name, cat_code, stype, url,
                            domain=domain, cite=cite, descr=descr)
    print(new_wbank)
    y_n = input('If the data source looks OK, press "y".')
    if y_n == 'y':
        ret = new_wbank.to_db()
        print(f'Return of insert: {ret=}')


def main():
    wbank_src = nb_interface()
    print(wbank_src)


if __name__ == "__main__":
    main()
