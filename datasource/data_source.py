"""
This is our base class that describes the interface
for all data sources.
"""

import random
import string
import json
from datetime import date
from http.client import OK

import requests
from requests.models import Response

import common.to_json as tjs
import common.params as prms
from common.str_utils import is_true
# our API fields
from common.custom_resp import custom_resp
import common.form_filler as ff

import data.apis as apis
import data.auth as auth
import data.cats as cats
import datasource.data_fmts as dfmts
import datasource.data_repo as repo
import datasource.domain as dom
import datasource.dtype as dtyp
import datasource.stype as styp
import datasource.url_loader as uldr

RAND_ID_LEN = 12
# guide number for front end forms:
DESCR_LEN = 255

TIME_SERIES = dtyp.TIME_SERIES
NO_PERMISSION = -5

A_KNOWN_CAT_CODE = cats.A_KNOWN_CAT_CODE
DAILY = styp.DAILY
DOM_DEFAULT = dom.DEFAULT

# fields (since we are using a dictionary for most of them):
OBJ_ID_NM = '_id'
API_ID = 'API_ID'
NAME = 'name'
CAT_CODE = 'cat_code'
DTYPE = dtyp.DTYPE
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
API_KEY_FLD = 'api_key'
URL = 'url'
PARAMS = 'params'
APISUBSET = 'APIsubset'
COUNTRY = 'country'
CREATE_DATE = 'create_date'

COL_HDR_PATH = 'col_hdr_path'
COL_HDR_KIND = 'col_hdr_kind'
DATA = 'data'
DATA_PATH = 'data_path'
DATA_KIND = 'data_kind'

HDR_LINE_NO = 'header_line_no'

# for API calls:
METHOD = 'method'
HEADERS = 'headers'
PAYLOAD = 'payload'
PARAMS = 'params'
URL = 'url'
VAR_PARAMS = 'variable_params'

# col fields:
DROP = 'drop'
RENAME = 'rename'
DOMAIN_TYPE = 'domain'  # eliminating old 'domain_type'!

# in a col description:
DICT_POS = 1

# data formats
CSV = 'csv'
JSON = 'json'
XML = 'xml'
DEF_FMT = JSON

DEF_API_SUBSET = {'KouKou': 1, 'SFA': 0, 'Africa': 0, 'Test': 0}


def get_and_del_fld(flds, fld_nm, default=None):
    """
    This should probably go in `common`!
    """
    val = default
    if fld_nm in flds:
        val = flds[fld_nm]
        del flds[fld_nm]
    return val


class SourceCol():
    """
    This class captures relevancies about one
    of the source's columns.
    """
    @classmethod
    def from_json(cls, name, flds):
        """
        These will come in from Mongo as {name1: {col_dict},
                                          name2: {col_dict}
                                          etc.
        So from_json takes name as a separate param.
        """
        return cls(name,
                   flds.get(DROP, False),
                   flds.get(RENAME, None),
                   flds.get(DOMAIN, DOM_DEFAULT))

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

    def get(self, key, default=None):
        """
        For backwards compatibility!
        """
        if key == DOMAIN:
            return self.get_domain()
        elif key == DROP:
            return self.get_drop()
        elif key == RENAME:
            return self.get_rename()
        else:
            raise KeyError(f'Bad col key: {key=}')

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

    def get_domain(self):
        return self.domain

    def get_rename(self):
        return self.rename

    def get_drop(self):
        return self.drop


class SourceColSet():
    """
    A collection of SourceCol.
    """
    @classmethod
    def from_json(cls, flds):
        """
        Will get a dict like:
            {'col1': {col vals},
             'col2': {col vals},
             etc.
            }
        """
        return cls(flds)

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

    def __iter__(self):
        return iter(self.cols)

    def __getitem__(self, key):
        return self.cols[key]


# some sample data for tests, etc.
GOOD_COL_NM = 'a good name'
GOOD_COL_RENM = 'another good one'

GOOD_COL_DICT = {'col1': {RENAME: 'col1A',
                          DROP: False,
                          DOMAIN: DOM_DEFAULT},
                 'col2': {RENAME: None,
                          DROP: True}}

GOOD_SOURCE_COL = SourceCol(GOOD_COL_NM,
                            rename=GOOD_COL_RENM,
                            drop=False,
                            domain=DOM_DEFAULT)

GOOD_COL_JSON = {DROP: False,
                 RENAME: GOOD_COL_RENM,
                 DOMAIN: DOM_DEFAULT}
DATASOURCE = 'DataSource'


class DataSource():
    """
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
        - use it to fetch the data it describes
        - populate it with the data we (might) have fetched
        - check if it has been populated
    """
    @classmethod
    def from_json(cls, flds):
        """
        Many of these fields have no meaningful default, so we just
        throw up a key error if they are missing!
        Callers must catch this!
        We are going to remove fields from dict once we have "used"
        them, just for cleanliness.
        """
        return cls(flds)

    def _validate_flds(self, flds):
        """
        Shorten and simplify init by putting the checking in here.
        """
        if not isinstance(flds[NAME], str):
            raise TypeError('Source name must be a string; '
                            + 'is {type(flds[NAME])=}')
        if not repo.cat_exists(flds[CAT_CODE]):
            raise ValueError(f'Bad {flds[CAT_CODE]=}')
        if DTYPE in flds:
            if not dtyp.is_valid_dtype(flds[DTYPE]):
                raise(ValueError('Bad value for dtype: '
                                 + f'{flds[DTYPE]=}'))
        else:
            self.flds[DTYPE] = TIME_SERIES
        # the SType constructor checks stype:
        self.flds[STYPE] = styp.SType(flds[STYPE])
        if FORMAT in flds:
            if not dfmts.is_valid_fmt(flds[FORMAT]):
                raise ValueError(f'Bad value for format: {flds[FORMAT]=}')
        else:
            self.flds[FORMAT] = JSON
        if DOMAIN in flds:
            if not dom.is_valid_domain(flds[DOMAIN]):
                raise ValueError(f'Bad value for domain: {flds[DOMAIN]=}')
        else:
            self.flds[DOMAIN] = dom.DEFAULT
        if DESCR in flds:
            if not isinstance(flds[DESCR], str):
                raise TypeError(f'Bad type for descr: {type(flds[DESCR])=}')
        if CITE in flds:
            if not isinstance(flds[CITE], str):
                raise TypeError(f'Bad type for cite: {type(flds[CITE])=}')

    def _fill_defaults(self, flds):
        if API_ID not in flds:
            # child classes probably have their own ID method, but...
            self.flds[API_ID] = self._gen_id()
        # If new, we assume we are adding an active data source!
        if ACTIVE not in flds:
            self.flds[ACTIVE] = True
        if CREATOR not in flds:
            self.flds[CREATOR] = type(self).__name__
        if COLS not in flds:
            flds[COLS] = {}
        self.flds[COLS] = SourceColSet(flds[COLS])
        self.flds[APISUBSET] = DEF_API_SUBSET

    def _gen_id(self, prefix=''):
        start_str = string.ascii_uppercase + string.digits
        return prefix.join(random.choice(start_str)
                           for i in range(RAND_ID_LEN))

    def _create_loader(self, flds):
        """
        So descendants with special URL construction can override.
        """
        self.loader = uldr.UrlLoader(flds.get(URL, ''))

    def __init__(self, flds):
        """
        We are going to use a `flds` dictionary for the data source
        data, since it is simpler to go in and out of Mongo that way.
        We'll try to concentrate validity checking in here, to leave
        the child classes uncluttered with it!
        In general, for mandatory fields, we will not check for the
        keys existence in flds, but just allow the key error to
        be raised.
        """
        self.flds = flds.copy()
        if not flds.get(API_ID, None):
            self.flds[API_ID] = self._gen_id()
        # default is load from URL; sub-classes can use a different loader:
        self._create_loader(flds)
        self.data = None  # Where to put the data.
        self._fill_defaults(flds)
        self._validate_flds(flds)
        # note when the record was created:
        if CREATE_DATE in flds:
            self.create_date = flds[CREATE_DATE]
        else:
            self.create_date = date.today().strftime("%d/%m/%Y")

    def to_json(self):
        """
        We don't want to include the `data` member in the JSON version of
        our data sources, because we are going to put this into the DB, and
        if we happen to have loaded the source's data, THAT should not go in
        the DB!
        And 'auth_key' is private.
        """
        return tjs.to_json(self, excludes=[DATA, AUTH_KEY, OBJ_ID_NM])

    def __getitem__(self, key):
        return self.flds[key]

    def __repr__(self):
        return json.dumps(self.to_json(), indent=4)

    def is_populated(self):
        return self.data is not None

    def get(self, key, default=None):
        if key in self.flds:
            return self.flds[key]
        else:
            return default

    def get_id(self):
        return self.flds[API_ID]

    def get_stype(self):
        return str(self.flds[STYPE])

    def get_data(self):
        """
        Return the data for this data source.
        Load it from source, IF needed.
        """
        if not self.is_populated():
            self.populate()
        return self.data

    def to_db(self, pass_phrase=None):
        """
        This is going to write this source to our db.
        """
        if auth.phrase_ok(type(self).__name__, pass_phrase):
            return apis.create_api(self.to_json())
        else:
            return NO_PERMISSION

    def populate(self):
        """
        Fetch the actual data for this ds.
        """
        req = make_data_req(self.to_json())
        if self.flds[FORMAT] == JSON:
            self.data = req.json()
        else:
            self.data = req.text
        return self.data


def make_data_req(api_info: dict) -> Response:
    """
    Make an API request.
    `api_info` should be the json of a data source.
    If MOCK_REQ is set to "True", then no external call will be made and
    a stock response will be given.
    """
    if is_true(prms.get_prop(MOCK_REQ, "False")):
        return custom_resp(MOCK_RESP_DATA)
    url = _bld_url(api_info)
    headers = api_info.get(HEADERS)
    payload = json.dumps(api_info.get(PAYLOAD))
    method = api_info.get(METHOD, 'GET')
    return requests.request(
        method=method,
        url=url,
        headers=headers,
        data=payload)


def _bld_url(api_info: dict) -> str:
    """
    Build the URL for the API.

    Parameters
    ----------
    api_info : dict
        The API to be called.

    Returns
    -------
    url : str
        The URL to be called, complete with query string.
    """
    _sub_var_params(api_info)
    params = api_info.get(PARAMS, None)
    url = api_info[URL]
    if params:
        url += '?'
        for k, v in params.items():
            url += f'&{k}={v}'
    return url


def _sub_var_params(api_info: dict):
    """
    Substitute variable_params and insert them into the api_info params.
    """
    for key in api_info.get(VAR_PARAMS, []):
        default = api_info[VAR_PARAMS][key]
        val = prms.get_prop(key, default)
        if PARAMS not in api_info:
            api_info[PARAMS] = dict()
        api_info[PARAMS][key] = val


DSRC_COMMON_FLDS = [
    {
        ff.FLD_NM: AUTH_KEY,
        ff.QSTN: 'Enter your authorization key:',
    },
    {
        ff.FLD_NM: NAME,
        ff.QSTN: 'What is the name of this API?'
    },
    {
        ff.FLD_NM: CAT_CODE,
        ff.QSTN: 'What category does this fall under?',
        ff.CHOICES: repo.fetch_cats()
    },
    {
        ff.FLD_NM: STYPE,
        ff.QSTN: 'What is its time period?',
        ff.CHOICES: styp.get_stype_map()
    },
    {
        ff.FLD_NM: DOMAIN,
        ff.QSTN: 'Enter a domain:',
        ff.CHOICES: dom.get_valid_domains(),
        ff.DEFAULT: DOM_DEFAULT,
    },
    {
        ff.FLD_NM: DESCR,
        ff.QSTN: 'Do you want to provide more description?',
        ff.OPT: True,
        # the length is just guidance to the front end:
        ff.FLD_LEN: DESCR_LEN,
    },
]


# constants to be used for tests
MOCK_REQ = 'MOCK_REQ'
MOCK_RESP_CODE = OK
MOCK_RESP_DATA = {"observations": [
                {"date": "2020-01-01",
                 "col1": 1,
                 "col2": 2
                 },
                {"date": "2020-02-01",
                 "col1": 3,
                 "col2": 4
                 }
            ]}

GOOD_DSRC_JSON = {API_ID: '111111',
                  NAME: 'hello world',
                  CAT_CODE: A_KNOWN_CAT_CODE,
                  STYPE: DAILY,
                  COLS: GOOD_COL_DICT}


def get_test_data_source():
    return DataSource(GOOD_DSRC_JSON)


def main():
    data_src = get_test_data_source()
    print(f'{data_src=}')


if __name__ == "__main__":
    main()
