"""
This is our abstract class that describes the base interface
for all data sources.
"""

from abc import ABC
import validators

import data.cats as cats
import datasource.domain as dom

TIME_SERIES = 'time series'
DOM_DEFAULT = dom.DEFAULT

URL = 'url'

# col fields:
DROP = 'drop'
RENAME = 'rename'
DOMAIN = 'domain_type'

DICT_VAL = 1


class SourceCol():
    """
    This class captures relevancies about one
    of the source's columns.
    """
    def __init__(self, name, drop=False, rename=None, domain=DOM_DEFAULT):
        if not isinstance(name, str):
            raise ValueError(f'SourceCol name must be str; is {type(name)=}')
        if rename is not None and not isinstance(rename, str):
            raise ValueError(f'SourceCol rename must be str or None; is \
                             {type(rename)=}')
        if not dom.is_valid_domain(domain):
            raise ValueError(f'SourceCol domain not valid; {domain=}')
        if drop and rename is not None:
            raise ValueError(f'Cannot both drop and rename col {name=}')
        self.name = name
        self.drop = drop
        self.rename = rename
        self.domain = domain

    def to_json(self):
        """
        The cols will be members of a `cols` dict, so we return a tuple
        of the name (which will be the key) and the value of the key.
        """
        vals = {DOMAIN: self.domain}
        if self.drop:
            vals[DROP] = True
        if self.rename:
            vals[RENAME] = self.rename
        return (self.name, vals)


class SourceColSet():
    """
    A collection of SourceCol.
    """
    def __init__(self, col_dict):
        self.cols = {}
        for nm in col_dict:
            self.cols[nm] = SourceCol(nm,
                                      col_dict[nm].get(DROP, False),
                                      col_dict[nm].get(RENAME, None),
                                      col_dict[nm].get(DOMAIN, DOM_DEFAULT))

    def to_json(self):
        """
        We're going to return a dictionary of the cols
        """
        json_ret = {}
        for nm in self.cols:
            json_ret[nm] = self.cols[nm].to_json()[DICT_VAL]
        return json_ret


class DataSource(ABC):
    """
    This is an abstract class that attempts to capture:
    To adequately describe a datasource, we need to know:
        - What is the data format of that source?
        - How do we fetch the data from that source?
            - API call
            - Web scraping
            - User file upload
            - DB query
        - Are there transformations we should (by default?) perform
          on that data?
        - How should we cite the source?
        - Can we add a helpful description?
        - Are there columns from the data source we need to ignore?

    Here is a rough scetch of what we might need:

        name -- obvious
        descr -- extended description beyond the name.
        url -- where is the data on the Internet?
        params -- what do we pass the URL to get our dataset?
        dtype_str -- is this a time series, or geo, or what?
        stype_str -- what is the period of the series?
        series_id -- does the provider give it a code?
        cat_code -- what category of data is this?
        col_hdr_path -- where do we find the column headers?
        col_hdr_kind -- what sort of data structure are they in?
        data_path -- where do we find the data?
        data_kind -- what sort of data structure is it in?
        cols -- a description of operations on the columns, like add or rename.
        cite -- do we cite someone for the data?
    """
    def __init__(self, name, cat_code, stype, dtype=TIME_SERIES,
                 cols=None, **kwargs):
        """
        Let's explicitly name (and require if no default) required
        fields, and use **kwargs for the rest.
        """
        if not isinstance(name, str):
            raise ValueError(f'Source name must be a string; is {type(name)=}')
        self.name = name
        if not cats.cats.cat_exists(cat_code):
            raise ValueError(f'Bad cat_code: {cat_code=}')
        self.cat_code = cat_code
        self.url = None
        if URL in kwargs:
            url = kwargs[URL]
            if not validators.url(url):
                raise ValueError(f'Invalid URL: {url=}')
            self.url = url
