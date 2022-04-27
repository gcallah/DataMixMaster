"""
This is our abstract class that describes the base interface
for all data sources.
"""

import random
import string
from abc import ABC, abstractmethod
import json

import common.to_json as tjs
import data.apis as apis
import data.auth as auth
import data.cats as cats
import datasource.domain as dom
import datasource.dtype as dtyp
import datasource.stype as styp

RAND_ID_LEN = 12

TIME_SERIES = dtyp.TIME_SERIES
NO_PERMISSION = -5

A_KNOWN_CAT_CODE = cats.A_KNOWN_CAT_CODE
DAILY = styp.DAILY
DOM_DEFAULT = dom.DEFAULT

# fields (since we are using a dictionary for most of them):
API_ID = 'API_ID'
NAME = 'name'
CAT_CODE = 'cat_code'
STYPE = styp.STYPE
CITE = 'cite'
DESCR = 'descr'
DOMAIN = 'domain'
AUTH_KEY = 'auth_key'
CREATOR = 'creator'
ACTIVE = 'active'
FORMAT = 'format'
COLS = 'cols'
KEY_TYPE = 'key_type'

HDR_LINE_NO = 'header_line_no'

# col fields:
DROP = 'drop'
RENAME = 'rename'
DOMAIN = 'domain_type'

# in a col description:
DICT_POS = 1

# data formats
CSV = 'csv'
JSON = 'json'
XML = 'xml'

VALID_FMTS = [CSV, JSON, XML]


def is_valid_fmt(fmt: str):
    return fmt in VALID_FMTS


DEF_API_SUBSET = {'KouKou': 1, 'SFA': 1, 'Africa': 0, 'Test': 1}


class SourceCol():
    """
    This class captures relevancies about one
    of the source's columns.
    """
    @classmethod
    def from_json(cls, name, json_dict):
        """
        These will come in from Mongo as {name1: {col_dict},
                                          name2: {col_dict}
                                          etc.
        So from_json takes name as a separate param.
        """
        return cls(name,
                   json_dict.get(DROP, False),
                   json_dict.get(RENAME, name),
                   json_dict.get(DOMAIN, DOM_DEFAULT))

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
    @classmethod
    def from_json(cls, json_dict):
        """
        Will get a dict like:
            {'col1': {col vals},
             'col2': {col vals},
             etc.
            }
        """
        return cls(json_dict)

    def __init__(self, col_dict):
        self.cols = {}
        for nm in col_dict:
            self.cols[nm] = SourceCol.from_json(nm, col_dict[nm])

    def to_json(self):
        """
        We're going to return a dictionary of the cols
        """
        json_ret = {}
        for nm in self.cols:
            json_ret[nm] = self.cols[nm].to_json()[DICT_POS]
        return json_ret

    def __repr__(self):
        return json.dumps(self.to_json())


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
        - name -- obvious
        - descr -- extended description beyond the name.
        - dtype -- is this a time series, or geo, or what?
        - stype -- what is the period of the series?
        - cat_code -- what category of data is this?
        - col_hdr_path -- where do we find the column headers?
        - col_hdr_kind -- what sort of data structure are they in?
        - data_path -- where do we find the data?
        - data_kind -- what sort of data structure is it in?
        - cols -- a description of ops on the columns, like add or rename.

    Finally, here are somethings we want to DO with a datasource:
        - store its properties in our database
        - write out its properties as JSON
        - use it to fetch the data is describes
        - populate it with the data we (might) have fetched
        - check if it has been populated
    """
    def __init__(self, name, cat_code, stype, dtype=TIME_SERIES,  # noqa CFQ002
                 fmt=JSON, cols={}, **kwargs):
        """
        Let's explicitly name (and require if no default) required
        fields, and use **kwargs for the rest.
        We are going to use a `flds` dictionary for most of the data source
        data, since it is simpler to go in and out of Mongo that way.
        We'll try to concentrate validity checking in here, to leave
        the child classes uncluttered with it!
        """
        self.data = None  # Where to put the data.
        self.flds = {}
        # to store any DB flds our classes don't specifically track
        # child classes probably have their own ID method, but...
        self.flds[API_ID] = self.gen_id()
        # We assume we are adding an active data source!
        self.flds[ACTIVE] = True
        if CREATOR in kwargs:
            self.flds[CREATOR] = kwargs[CREATOR]
        else:
            self.flds[CREATOR] = type(self).__name__
        if not isinstance(name, str):
            raise TypeError(f'Source name must be a string; is {type(name)=}')
        self.flds[NAME] = name
        if not cats.cat_exists(cat_code):
            raise ValueError(f'Bad {cat_code=}')
        self.flds[CAT_CODE] = cat_code
        if not dtyp.is_valid_dtype(dtype):
            raise(ValueError(f'Bad value for dtype: {dtype=}'))
        self.flds[dtyp.DTYPE] = dtype
        self.flds[STYPE] = styp.SType(stype)
        if not is_valid_fmt(fmt):
            raise ValueError(f'Bad value for format: {fmt=}')
        self.flds[FORMAT] = fmt
        self.flds[COLS] = SourceColSet(cols)
        if DESCR in kwargs:
            if not isinstance(kwargs[DESCR], str):
                raise TypeError(f'Bad type for descr: {type(kwargs[DESCR])=}')
        if CITE in kwargs:
            if not isinstance(kwargs[CITE], str):
                raise TypeError(f'Bad type for cite: {type(kwargs[CITE])=}')
        for fld_nm in kwargs:
            print(f'Adding {fld_nm=} to flds')
            self.flds[fld_nm] = kwargs[fld_nm]

    def gen_id(self, prefix=''):
        start_str = string.ascii_uppercase + string.digits
        return prefix.join(random.choice(start_str)
                           for i in range(RAND_ID_LEN))

    def to_json(self):
        """
        We don't want to include the `data` member in the JSON version of
        our data sources, because we are going to put this into the DB, and
        if we happen to have loaded the source's data, THAT should not go in
        the DB!
        """
        return tjs.to_json(self, excludes=['data'])

    def __repr__(self):
        return json.dumps(self.to_json(), indent=4)

    def is_populated(self):
        return self.data is not None

    def get_id(self):
        return self.flds[API_ID]

    def get_data(self):
        return self.data

    def to_db(self, pass_phrase=None):
        """
        This is going to write this source to our db.
        """
        if auth.phrase_ok(type(self).__name__, pass_phrase):
            return apis.create_api(self.to_json())
        else:
            return NO_PERMISSION

    @abstractmethod
    def populate(self):
        """
        Can't populate an abstract data source!
        """
        pass


class TestDataSource(DataSource):
    """
    Let's provide tests a way to test this abstract class with a concrete
    instance.
    We need to override the abstract method populate() in order
    to instantiate a test object that can be used to test the abstract
    class.
    When further abstract methods are added in the future, we must
    provide concrete instantiations of them here!
    """
    def __init__(self, name, cat_code, stype, cols={}, **kwargs):
        super().__init__(name, cat_code, stype, cols=cols, **kwargs)

    def to_db(self):
        """
        UN-abstracting this method for tests!
        """
        pass

    def populate(self):
        """
        UN-abstracting this method for tests!
        """
        self.data = 'Just something to put here!'


def get_test_data_source():
    return TestDataSource('Testing', A_KNOWN_CAT_CODE, DAILY)


def main():
    data_src = get_test_data_source()
    print(f'{data_src=}')


if __name__ == "__main__":
    main()
