"""
This is our class that describes FRED data sources.
(FRED is the St. Louis Fed's data site.)
"""
import os

import data.apis as apis
import datasource.api_source as asrc


# A bunch o' constants for FRED:
FRED = 'FRED'
FRED_OBSERVATIONS = 'observations'
FRED_COL_HDR_KIND = 'key'
FRED_DATA_KIND = 'value'
FRED_URL = 'https://api.stlouisfed.org/fred/series/observations'
FRED_DATA_COL = 'value'
REALTIME_START = 'realtime_start'
REALTIME_END = 'realtime_end'
SERIES_ID = 'series_id'
API_KEY_FLD = 'api_key'
FRED_API_KEY = os.getenv('FAK', None)
FILE_TYPE_FLD = 'file_type'
FILE_TYPE = 'json'
FRED_CITE = '[FRED]'


class FredSource(asrc.ApiSource):
    """
    Used for data sources from FRED.
    """
    def __init__(self, name, cat_code, stype, cols={}, **kwargs):  # noqa CFQ002
        """
        Let's explicitly name (and require if no default) required
        fields, and use **kwargs for the rest.
        """
        super().__init__(name, cat_code, stype, url=FRED_URL,
                         cols=cols, **kwargs)
        self.col_hdr_path = kwargs.get(apis.COL_HDR_PATH, '')

    def populate(self):
        """
        This is going to load from the actual API... down the road!
        """
        self.populated = True


def nb_interface():
    """
    This will help us set up an instance from a notebook.
    Could be used from the command line as well.
    """
    print('For optional fields just hit Enter if you do not want a value.')
    name = input('What is the name of this API? ')
    cat_code = input('What is the cat_code? (consult list of valid codes) ')
    stype = input('What is the stype? (consult list of valid stypes) ')
    url = input('What is the URL? (must be a valid URL) ')
    descr = input('Can you provide a richer description of this API? ')
    return FredSource(name, cat_code, stype, url, descr=descr)


def main():
    api_src = nb_interface()
    print(api_src)


if __name__ == "__main__":
    main()
