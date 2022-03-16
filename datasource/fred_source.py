"""
This is our class that describes FRED data sources.
(FRED is the St. Louis Fed's data site.)
"""
import os

import data.apis as apis
import datasource.domain as dom
import datasource.stype as styp
import datasource.data_source as dsrc
import datasource.api_source as asrc


# A bunch o' constants for FRED:
API_KEY_FLD = asrc.API_KEY_FLD
FRED = 'FRED'
FRED_OBSERVATIONS = 'observations'
FRED_COL_HDR_KIND = 'key'
FRED_DATA_KIND = 'value'
FRED_URL = 'https://api.stlouisfed.org/fred/series/observations'
FRED_DATA_COL = 'value'
RT_START = 'realtime_start'
RT_END = 'realtime_end'
SERIES_ID = 'series_id'
FRED_API_KEY = os.getenv('FAK', None)
FILE_TYPE_FLD = 'file_type'
FILE_TYPE = 'json'
FRED_CITE = '[FRED]'


class FredSource(asrc.ApiSource):
    """
    Used for data sources from FRED.
    """
    def __init__(self, name, cat_code, stype, series_id,  # noqa CFQ002
                 domain=dsrc.DOM_DEFAULT, cite='', descr='', **kwargs):
        """
        Let's explicitly name (and require if no default) required
        fields, and use **kwargs for the rest.
        """
        super().__init__(name, cat_code, stype, url=FRED_URL, **kwargs)
        self.active = True  # We assume we are adding an active API!
        self.API_ID = series_id
        self.series_id = series_id
        # this is a list because some APIs require traversing levels:
        self.col_hdr_path = [FRED_OBSERVATIONS]
        self.col_hdr_kind = FRED_COL_HDR_KIND
        # this is a list because some APIs require traversing levels:
        self.data_path = [FRED_OBSERVATIONS]
        self.data_kind = FRED_DATA_KIND
        self.params = None
        self.cite = cite
        self.descr = descr
        self.APIsubset = asrc.DEF_API_SUBSET
        self.cols = dsrc.SourceColSet({FRED_DATA_COL: {dsrc.RENAME: name,
                                                       dsrc.DOMAIN: domain},
                                       RT_START: {dsrc.DROP: True},
                                       RT_END: {dsrc.DROP: True}})
        self.params = {SERIES_ID: series_id, API_KEY_FLD: FRED_API_KEY,
                       FILE_TYPE_FLD: FILE_TYPE}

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
    domain = input(f'What is the domain? (valid: {dom.get_valid_domains()}) ')
    series_id = input('What is the series_id? (from FRED) ')
    cite = input('How should we cite this API? ')
    descr = input('Can you provide a richer description of this API? ')
    new_fred = FredSource(name, cat_code, stype, series_id,
                          domain=domain, cite=cite, descr=descr)
    print(new_fred)
    y_n = input('If the data source looks OK, press "y".')
    if y_n == 'y':
        ret = new_fred.to_db()
        print(f'Return of insert: {ret=}')


def main():
    fred_src = nb_interface()
    print(fred_src)


if __name__ == "__main__":
    main()
