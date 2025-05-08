"""
This file should contain all constants for dealing with APIs that need to
be shared amongst multiple modules.
"""
from backendcore.common.constants import (  # noqa F401
    AUTH,
)

from common.constants import (  # noqa F401
    AUTH_KEY,
    CREATE_DATE,
    END_DATE,
    NAME,
    OBJ_ID_NM,
    PASS_PHRASE,
    START_DATE,
)

ACTIVE = 'active'
AGE = 'age'
API_COLLECT = 'APIs'
API_ID = 'API_ID'
API_IDS = 'api_ids'
API_KEY_FLD = 'api_key'
API_NM = 'name'  # get rid of this soon!
API_SUBSET = 'APIsubset'
BY_COL_NM = 'BY_NAME'
CAT_CODE = 'cat_code'
CAT_CODE2 = 'cat_code2'
CITE = 'cite'
COL_TYPE = 'type'
COUNTRY = 'country'
CNTRY_CODE = 'three_char_code'  # we default to using the 3-char codes
CNTRY_CODE2 = 'two_char_code'  # but store these as well
CNTRY_NM = 'name'
COL_HDR_PATH = 'col_hdr_path'
COLS = 'cols'
CREATOR = 'creator'
DATA = 'data'
# I think we can eliminate this next one:
DATA_DESCR = 'description'
DATA_PATH = 'data_path'
DATE = 'Date'
DATE_RANGE = 'DateRange'
DEF_PK_NM = 'date'
DESCR = 'descr'
DOMAIN = 'domain'
DROP = 'drop'
DTYPE = 'dtype'  # this name is dumb and should be changed
FOOTNOTES = 'footnotes'
GEOGRAPHIC = 'geographic'
HDR_LINE_NO = 'header_line_no'
DEF_HDR_LINE = 1
KEY_TYPE = 'key_type'
LINK = 'link'
MISC = 'misc'
MULTI_COL_DATE = 'MULTI_COL'
PARAMS = 'params'
PK_NM = 'pk_nm'
PK_FMT = 'pk_fmt'
POSTAL_CODE = 'postal code'
PROVINCE = 'province'
RENAME = 'rename'
RESULTS = 'results'
SOURCE = 'source'
STATE_CODE = 'state_code'
STYPE = 'stype'  # this name is also dumb and should be changed
STYPES = 'STypes'
TIME_SERIES = 'time series'
TITLE = 'title'  # in case different from name
UNITS = 'units'
URL = 'url'
USER = 'user'

ALL = 'all'
ANY = 'any'
DATA_COL = 'data_col'
DATA_COL_LEGACY = 'data_col'
DICT = 'dict'
DICT_TYPE = 'type'
KEY = 'key'
LEGACY = 'legacy'
LIST = 'list'
PATHING_LEGACY = 'data_path'
POS = 'pos'
POS_SINGLE = 'single'
POS_TYPE = 'pos_type'
STRUCT = 'struct'
VAL = 'value'
