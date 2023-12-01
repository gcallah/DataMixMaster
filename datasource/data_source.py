"""
This is our base class that describes the interface
for all data sources.
"""

import random
import string
import json

from common.api_consts import (
    ACTIVE,
    API_ID,
    API_SUBSET,
    CAT_CODE,
    CAT_CODE2,
    CITE,
    COL_TYPE,
    COLS,
    COUNTRY,
    CREATE_DATE,
    DATA,
    DESCR,
    DOMAIN,
    DROP,
    DTYPE,
    NAME,
    OBJ_ID_NM,
    PASS_PHRASE,
    RENAME,
    STYPE,
    TIME_SERIES,
    UNITS,
    URL,
    LEGACY,
    DATA_COL_LEGACY,
    DATA_COL,
)
from common.constants import START_DATE, END_DATE
import common.form_filler as ff
import common.to_json as tjs
import common.time_fmts as tfmt

import api_data.api_query as aqry
import api_data.cat_query as cat_qry

import data.auth as auth
import data.data_fmts as dfmts
import data.domain as dom
import data.freq as frq

import geo_data.country_query as cqry

import datasource.col as col
import datasource.dtype as dtyp
import datasource.url_loader as uldr
from datasource.repo_obj import RepoObj

RAND_ID_LEN = 12
# guide number for front end forms:
NAME_LEN = 80
DESCR_LEN = 255

A_KNOWN_CAT_CODE = cat_qry.A_KNOWN_CAT_CODE
DAILY = frq.DAILY
DOM_DEFAULT = dom.DEFAULT

# in a col description:
DICT_POS = 1

# data formats
FORMAT = dfmts.FORMAT
CSV = dfmts.CSV
JSON = dfmts.JSON
DEF_FMT = JSON

BAD_VAL_FOR = 'Bad value for'

NO_AUTH_MSG = 'Pass phrase / user combination invalid'

DEF_API_SUBSET = {'KouKou': 1, 'SFA': 1, 'Africa': 0, 'Test': 1}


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
                   drop=flds.get(DROP, False),
                   rename=flds.get(RENAME, None),
                   domain=flds.get(DOMAIN, DOM_DEFAULT),
                   col_type=flds.get(COL_TYPE, col.UNKNOWN))

    def __init__(self, name, drop=False, rename=None, domain=DOM_DEFAULT,
                 col_type=col.UNKNOWN):
        if not isinstance(name, str):
            raise TypeError(f'SourceCol name must be str; is {type(name)=}')
        if rename is not None and not isinstance(rename, str):
            raise TypeError(f'SourceCol rename must be str or None; is \
                             {type(rename)=}')
        if not dom.is_valid(domain):
            raise ValueError(f'SourceCol domain not valid; {domain=}')
        if drop and rename is not None:
            raise ValueError(f'Cannot both drop and rename col {name=}')
        self.name = name
        self.drop = drop
        self.rename = rename
        self.domain = domain
        self.col_type = col_type

    def get(self, key, default=None):
        """
        For backwards compatibility!
        """
        ret = None
        if key == DOMAIN:
            ret = self.get_domain()
        elif key == DROP:
            ret = self.get_drop()
        elif key == RENAME:
            ret = self.get_rename()
        elif key == COL_TYPE:
            ret = self.get_col_type()
        else:
            raise KeyError(f'Bad col key: {key=}')
        return ret

    def to_json(self):
        """
        The cols will be members of a `cols` dict, so we return a tuple
        of the name (which will be the key) and the value of the key.
        """
        vals = {DOMAIN: self.domain}
        if self.col_type:
            vals[COL_TYPE] = self.col_type
        if self.drop:
            vals[DROP] = True
        if self.rename:
            vals[RENAME] = self.rename
        return (self.name, vals)

    def get_domain(self):
        return self.domain

    def get_col_type(self):
        return self.col_type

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

COL_POS = 0
COL_NM = 1
OMIT = 'omit'
INCLUDE = 'include'

FAKE_1 = 'fake_col1'
FAKE_2 = 'fake_col2'
INIT_NM = 'init_name'
RENAMED_NM = 'renamed_nm'
TEST_COLS_TO_OMIT = [FAKE_1, FAKE_2]
TEST_COL_TO_INCLUDE = (INIT_NM, RENAMED_NM)
TEST_DATA_COL_RES = {
    INIT_NM: {RENAME: RENAMED_NM},
    FAKE_1: {DROP: True},
    FAKE_2: {DROP: True},
}


def get_data_col(cols_to_omit: list, col_to_include: tuple) -> dict:
    """
    Creates the data col field given the fields to omit and the field to
    include. The col to include contains both the column's name in the
    datasource, and what it should be renamed to.
    """
    col_set = {}
    col_set[col_to_include[COL_POS]] = {RENAME: col_to_include[COL_NM]}
    for curr_col in cols_to_omit:
        col_set[curr_col] = {DROP: True}
    return col_set


class DataSource(RepoObj):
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
        - freq -- what is the period of the series?
        - cat_code -- what category of data is this?
        - col_hdr_path -- where do we find the column headers?
        - data_path -- where do we find the data?
        - cols -- a description of ops on the columns, like add or rename.
        - legacy -- which features are no longer legacy features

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
        """
        return cls(flds)

    def _validate_flds(self, flds):
        """
        Shorten and simplify init by putting the checking in here.
        """
        if not isinstance(flds[NAME], str):
            raise TypeError('Source name must be a string; '
                            + 'is {type(flds[NAME])=}')
        if not cat_qry.exists(flds[CAT_CODE]):
            raise ValueError(f'Bad {flds[CAT_CODE]=}')
        if DTYPE in flds:
            if not dtyp.is_valid_dtype(flds[DTYPE]):
                raise ValueError(f'{BAD_VAL_FOR} dtype: {flds[DTYPE]=}')
        else:
            self.flds[DTYPE] = TIME_SERIES
        # the Freq constructor checks freq:
        self.flds[STYPE] = frq.Freq(flds[STYPE])
        if FORMAT in flds:
            if not dfmts.is_valid_fmt(flds[FORMAT]):
                raise ValueError(f'{BAD_VAL_FOR} format: {flds[FORMAT]=}')
            self.flds[FORMAT] = flds[FORMAT]
        else:
            self.flds[FORMAT] = JSON
        if DOMAIN in flds:
            if not dom.is_valid(flds[DOMAIN]):
                raise ValueError(f'{BAD_VAL_FOR} domain: {flds[DOMAIN]=}')
        else:
            self.flds[DOMAIN] = dom.DEFAULT
        if DESCR in flds:
            if not isinstance(flds[DESCR], str):
                raise TypeError(f'Bad type for descr: {type(flds[DESCR])=}')
        if CITE in flds:
            if not isinstance(flds[CITE], str):
                raise TypeError(f'Bad type for cite: {type(flds[CITE])=}')
        if COUNTRY in flds and flds[COUNTRY]:
            # we will allow blank a country field for now!
            if not cqry.exists(flds[COUNTRY]):
                raise ValueError(f'Bad value for country: {flds[COUNTRY]=}')

    def _defaults(self, flds):
        if API_ID not in flds:
            # child classes probably have their own ID method, but...
            self.flds[API_ID] = self._gen_id()
        else:
            self.flds[API_ID] = flds[API_ID]
        # If new, we assume we are adding an active data source!
        if ACTIVE not in flds:
            self.flds[ACTIVE] = True
        if API_SUBSET not in flds:
            self.flds[API_SUBSET] = DEF_API_SUBSET
        self.flds[DOMAIN] = flds.get(DOMAIN)
        if not self.flds[DOMAIN]:
            raise ValueError(f'No domain specified for {self.flds[API_ID]}')

    def _init_cols(self, flds, **kwargs):
        if COLS not in flds:
            flds[COLS] = {}

        if (flds.get(LEGACY, {}).get(DATA_COL_LEGACY, True) is False and
           OMIT in kwargs):
            flds[COLS] = get_data_col(kwargs[OMIT],
                                      (flds[DATA_COL], flds[NAME]))
        elif OMIT in kwargs and INCLUDE in kwargs:
            flds[COLS] = get_data_col(kwargs[OMIT],
                                      kwargs[INCLUDE])

        self.flds[COLS] = SourceColSet(flds[COLS])

    def _gen_id(self, prefix=''):
        start_str = string.ascii_uppercase + string.digits
        return prefix.join(random.choice(start_str)
                           for i in range(RAND_ID_LEN))

    def _create_loader(self, flds):
        """
        So descendants with special URL construction can override.
        """
        self.loader = uldr.UrlLoader(flds.get(URL, ''))

    def _check_mand_flds(self, flds):
        return True

    def _dsrc_specific(self, flds):
        pass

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
        super().__init__()
        # we might have filled in a field in the child, so:
        for fld in flds:
            if fld not in self.flds:
                self.flds[fld] = flds[fld]
        if not self.flds.get(API_ID, None):
            self.flds[API_ID] = self._gen_id()
        # default is load from URL; sub-classes can use a different loader:
        self._defaults(flds)
        self._create_loader(flds)
        self.data = None  # Where to put the data.
        self._init_cols(flds)
        self._dsrc_specific(flds)
        self._validate_flds(flds)
        # note when the record was created:
        if CREATE_DATE in flds:
            self.create_date = flds[CREATE_DATE]
        else:
            self.create_date = tfmt.get_today()

    def to_json(self):
        """
        We don't want to include the `data` member in the JSON version of
        our data sources, because we are going to put this into the DB, and
        if we happen to have loaded the source's data, THAT should not go in
        the DB!
        And PASS_PHRASE is private.
        """
        return tjs.to_json(self, excludes=[DATA, PASS_PHRASE, OBJ_ID_NM])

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

    def get_start_date(self):
        return self.flds.get(START_DATE, None)

    def get_end_date(self):
        return self.flds.get(END_DATE, None)

    def get_freq(self):
        return str(self.flds[STYPE])

    def get_data(self):
        """
        Return the data for this data source.
        Load it from source, IF needed.
        """
        if not self.is_populated():
            self.populate()
        return self.data

    def to_db(self, pass_phrase, user):
        """
        This is going to write this source to our db.
        """
        if auth.phrase_ok(type(self).__name__, pass_phrase,
                          user):
            return aqry.create_api(self.to_json())
        else:
            raise ValueError(NO_AUTH_MSG)

    def populate(self):
        """
        Fetch the actual data for this ds.
        """
        if self.loader:
            self.data = self.loader.load(self.to_json())
        return self.data

    def is_temp_data(self):
        """
        Some data is not permanent so treated differently sometimes.
        """
        return False


DSRC_COMMON_FLDS = [
    {
        ff.FLD_NM: PASS_PHRASE,
        ff.QSTN: 'Enter your pass phrase:',
        ff.INPUT_TYPE: ff.PASSWORD,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: NAME,
        ff.QSTN: 'What is the name of this data source?',
        ff.FLD_LEN: NAME_LEN,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: CAT_CODE,
        ff.QSTN: 'What category does this fall under?',
        ff.CHOICES: cat_qry.get_choices(),
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: CAT_CODE2,
        ff.QSTN: 'Do you want to add a secondary category?',
        ff.CHOICES: cat_qry.get_choices(),
        ff.OPT: True,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: STYPE,
        ff.QSTN: 'What is its time period?',
        ff.CHOICES: frq.get_choices(),
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: START_DATE,
        ff.QSTN: 'What is the start date for this data (YYYY-MM-DD)? (opt.)',
        ff.OPT: True,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: END_DATE,
        ff.QSTN: 'If this data set is not current, you may enter an end date '
                 + 'for this data (YYYY-MM-DD). (opt.)',
        ff.OPT: True,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: DOMAIN,
        ff.QSTN: 'Enter the type of data the source contains, if there is '
                 + 'just one data type:',
        ff.CHOICES: dom.get_choices(),
        ff.DEFAULT: DOM_DEFAULT,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: UNITS,
        ff.QSTN: 'What are the units?',
        ff.FLD_LEN: NAME_LEN,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: DESCR,
        ff.QSTN: 'Do you want to provide more description (opt.)?',
        ff.OPT: True,
        # the length is just guidance to the front end:
        ff.FLD_LEN: DESCR_LEN,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
]


TEST_API_ID = '111111'
GOOD_DSRC_JSON = {API_ID: TEST_API_ID,
                  NAME: 'hello world',
                  CAT_CODE: 'MACRO',
                  DTYPE: TIME_SERIES,
                  STYPE: DAILY,
                  COLS: GOOD_COL_DICT,
                  DOMAIN: DOM_DEFAULT,
                  API_SUBSET: DEF_API_SUBSET}


def get_form_descr():
    return ff.get_form_descr(DSRC_COMMON_FLDS)


def get_test_data_source():
    return DataSource(GOOD_DSRC_JSON)


def main():
    data_src = get_test_data_source()
    print(f'{data_src=}')


if __name__ == "__main__":
    main()
