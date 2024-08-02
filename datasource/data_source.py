"""
This is our base class that describes the interface
for all data sources.
"""

import random
import string
import json
from copy import deepcopy

import backendcore.data.db_connect as dbc
import backendcore.data.form_filler as ff
import backendcore.data.to_json as tjs
import backendcore.common.time_fmts as tfmt
import backendcore.security.feature_password as ftpw

from common.api_consts import (
    ACTIVE,
    API_COLLECT,
    API_ID,
    API_SUBSET,
    CAT_CODE,
    CAT_CODE2,
    CITE,
    COUNTRY,
    COL_HDR_PATH,
    CREATE_DATE,
    DATA,
    DATA_COL,
    DATA_PATH,
    DESCR,
    DEF_HDR_LINE,
    DOMAIN,
    DTYPE,
    HDR_LINE_NO,
    KEY_TYPE,
    MULTI_COL_DATE,
    NAME,
    OBJ_ID_NM,
    PASS_PHRASE,
    PARAMS,
    PK_NM,
    PK_FMT,
    TIME_SERIES,
    UNITS,
    URL,
    STYPE,
    SOURCE,
)
from common.constants import START_DATE, END_DATE

import api_data.cat_query as cat_qry

import data.data_fmts as dfmts
import data.domain as dom
import data.freq as frq

import geo_data.country_query as cqry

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
HTML = dfmts.HTML
DEF_FMT = JSON

BAD_VAL_FOR = 'Bad value for'

NO_AUTH_MSG = 'Pass phrase / user combination invalid'

DEF_API_SUBSET = {'KouKou': 1, 'SFA': 1, 'Africa': 0, 'Test': 1}


# some sample data for tests, etc.
GOOD_COL_NM = 'a good name'
GOOD_COL_RENM = 'another good one'

GOOD_DATA_COL = 'col1'

DATASOURCE = 'DataSource'

COL_POS = 0
COL_NM = 1

FAKE_1 = 'fake_col1'
FAKE_2 = 'fake_col2'
INIT_NM = 'init_name'
RENAMED_NM = 'renamed_nm'
TEST_DATA_COL = RENAMED_NM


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

    def get_flds_to_remove(self):
        """
        By default no fields are removed for the database version of a
        datasource.
        """
        return []

    def _validate_flds(self, flds):
        """
        Shorten and simplify init by putting the checking in here.
        """
        if not isinstance(flds[NAME], str):
            raise TypeError('Source name must be a string; '
                            + 'is {type(flds[NAME])=}')
        if not cat_qry.exists(flds[CAT_CODE]):
            raise ValueError(f'{BAD_VAL_FOR} {CAT_CODE}: {flds[CAT_CODE]=}')
        if DTYPE in flds:
            if not dtyp.is_valid_dtype(flds[DTYPE]):
                raise ValueError(f'{BAD_VAL_FOR} {DTYPE}: {flds[DTYPE]=}')
        else:
            self.flds[DTYPE] = TIME_SERIES
        # the Freq constructor checks freq:
        self.flds[STYPE] = frq.Freq(flds[STYPE])
        if FORMAT in flds:
            if not dfmts.is_valid_fmt(flds[FORMAT]):
                raise ValueError(f'{BAD_VAL_FOR} {FORMAT}: {flds[FORMAT]=}')
            self.flds[FORMAT] = flds[FORMAT]
        else:
            self.flds[FORMAT] = JSON
        if DOMAIN in flds:
            if not dom.is_valid(flds[DOMAIN]):
                raise ValueError(f'{BAD_VAL_FOR} {DOMAIN}: {flds[DOMAIN]=}')
        else:
            self.flds[DOMAIN] = dom.DEFAULT
        if DESCR in flds:
            if not isinstance(flds[DESCR], str):
                raise TypeError(f'Bad type for {DESCR}: {type(flds[DESCR])=}')
        if CITE in flds:
            if not isinstance(flds[CITE], str):
                raise TypeError(f'Bad type for {CITE}: {type(flds[CITE])=}')
        if COUNTRY in flds and flds[COUNTRY]:
            # we will allow blank a country field for now!
            if not cqry.exists(flds[COUNTRY]):
                raise ValueError(f'Bad value for {COUNTRY}: {flds[COUNTRY]=}')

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

    def _gen_id(self, prefix=''):
        start_str = string.ascii_uppercase + string.digits
        return prefix.join(random.choice(start_str)
                           for i in range(RAND_ID_LEN))

    def _init_cols(self, flds):
        self.flds[DATA_COL] = flds.get(DATA_COL, '')

    def _create_loader(self, flds):
        """
        So descendants with special URL construction can override.
        """
        self.loader = uldr.UrlLoader(self.flds.get(URL, ''))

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
        self._init_cols(flds)
        self._create_loader(flds)
        self.data = None  # Where to put the data.
        self._dsrc_specific(flds)
        self._validate_flds(flds)
        # note when the record was created:
        if CREATE_DATE in flds:
            self.create_date = flds[CREATE_DATE]
        else:
            self.create_date = tfmt.get_today()

    def to_json(self, exclude=True):
        """
        We don't want to include the `data` member in the JSON version of
        our data sources, because we are going to put this into the DB, and
        if we happen to have loaded the source's data, THAT should not go in
        the DB!
        And PASS_PHRASE is private.
        """
        excludes = []
        if exclude:
            excludes = [DATA, PASS_PHRASE, OBJ_ID_NM]
            excludes += self.get_flds_to_remove()
        return tjs.to_json(self, excludes)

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
        return self.flds.get(START_DATE, '')

    def get_end_date(self):
        return self.flds.get(END_DATE, '')

    def get_freq(self):
        return str(self.flds[STYPE])

    def get_data_col(self):
        return self.flds.get(DATA_COL, None)

    def get_key_type(self):
        return self.flds.get(KEY_TYPE, None)

    def get_multi_col_date_parts(self):
        return self.flds.get(MULTI_COL_DATE, None)

    def get_pk_nm(self):
        return self.flds.get(PK_NM, None)

    def get_pk_fmt(self):
        return self.flds.get(PK_FMT, None)

    def get_stype(self):
        return self.flds.get(STYPE, None)

    def get_dtype(self):
        return self.flds.get(DTYPE, TIME_SERIES)

    def get_units(self):
        return self.flds.get(UNITS, None)

    def get_source(self):
        return self.flds.get(SOURCE, None)

    def get_descr(self):
        return self.flds.get(DESCR, '')

    def get_cite(self):
        return self.flds.get(CITE, '')

    def get_domain(self):
        return self.flds.get(DOMAIN, DOM_DEFAULT)

    def get_url(self):
        return self.flds.get(URL, None)

    def get_params(self):
        return self.flds.get(PARAMS, None)

    def get_name(self):
        return self.flds.get(NAME, '')

    def get_format(self):
        return self.flds.get(FORMAT, DEF_FMT)

    def get_data_path(self):
        return self.flds.get(DATA_PATH, {})

    def get_hdr_path(self):
        return self.flds.get(COL_HDR_PATH, {})

    def get_hdr_line_no(self):
        return self.flds.get(HDR_LINE_NO, DEF_HDR_LINE)

    def get_method(self):
        return self.flds.get(uldr.METHOD, uldr.GET)

    def get_headers(self):
        return self.flds.get(uldr.HEADERS, None)

    def get_payload(self):
        return self.flds.get(uldr.PAYLOAD, None)

    def get_json(self):
        return self.flds.get(uldr.JSON, None)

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
        if ftpw.phrase_ok(type(self).__name__, pass_phrase,
                          user):
            db_nm = dbc.setup_connection(dbc.API_DB)
            return dbc.insert_doc(db_nm, API_COLLECT, self.to_json())
        else:
            raise ValueError(NO_AUTH_MSG)

    def populate(self):
        """
        Fetch the actual data for this ds.
        """
        if self.loader:
            self.data = self.loader.load(self)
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
                  DATA_COL: GOOD_DATA_COL,
                  DOMAIN: DOM_DEFAULT,
                  API_SUBSET: DEF_API_SUBSET}


def get_form_descr():
    return ff.get_form_descr(DSRC_COMMON_FLDS)


def get_good_dsrc_json():
    return deepcopy(GOOD_DSRC_JSON)


def get_test_data_source(update: dict = {}, omit: list = []):
    curr_json = {**GOOD_DSRC_JSON, **update}
    for key in omit:
        if key in curr_json:
            del curr_json[key]
    return DataSource.from_json(curr_json)


def main():
    data_src = get_test_data_source()
    print(f'{data_src=}')


if __name__ == "__main__":
    main()
