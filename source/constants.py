"""
Contains the program's constants.
"""

# DataSet fields
NAME = 'name'
DESCR = 'descr'
DTYPE = 'dtype'
STYPE = 'stype'
API_RESP_HDRS = 'api_resp_hdrs'
OUR_HDRS = 'our_hdrs'
COL_NAMES = 'col_names'
DATA = 'data'

# Labels indicating the structure of an API's response JSON.
COL_HDR_PATH = 'col_hdr_path'
COL_HDR_KIND = 'col_hdr_kind'
DATA_PATH = 'data_path'
DATA_KIND = 'data_kind'

KEY = 'key'
VALUE = 'value'
SEPARATE_LIST = 'separate list'
FIRST_DATA_ELEMENT = 'first data element'
SUBSEQUENT_DATA_ELEMENTS = 'subsequent data elements'

# dtypes
TIME_SERIES = 'time series'
GEOGRAPHIC = 'geographic'
AGE = 'age'

# stypes
DAILY = 'D'
MONTHLY = 'M'
YEARLY = 'Y'
POSTAL_CODE = 'postal code'

# primary key names
DATE = 'date'

# helpful (dtype, stype) mappings
TYPE_TO_PRIMARY_KEY = {
    (TIME_SERIES, DAILY): DATE,
    (TIME_SERIES, MONTHLY): DATE,
    (TIME_SERIES, YEARLY): DATE,
    (GEOGRAPHIC, POSTAL_CODE): POSTAL_CODE,
    (AGE, YEARLY): AGE
}

TYPE_TO_DATE_FORMAT = {
    (TIME_SERIES, DAILY): '%Y-%m-%d',
    (TIME_SERIES, MONTHLY): '%Y-%m',
    (TIME_SERIES, YEARLY): '%Y'
}
