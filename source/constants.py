# Copyright © 2020 API MixMaster LLC. All rights reserved.
"""
Constants that are used throughout the program.

Attributes
----------
GET : str
    GET HTTP request.
POST : str
    POST HTTP request.

TIME_SERIES : str
    A dtype.
GEOGRAPHIC : str
    A dtype.
AGE : str
    A dtype.

DAY : str
    A time series stype.
BEG_MONTH : str
    A time series stype.
END_MONTH : str
    A time series stype.
BEG_YEAR : str
    A time series stype.
END_YEAR : str
    A time series stype.
POSTAL_CODE : str
    A geographic stype. Also the standard primary key name for postal codes.

SUB_PROC_RESP_SEP : str
    Separates the subprocess's response code from the response content.

NAME : str
    DataSet name field.
DESCR : str
    DataSet description field.
TAG: str
    An identifier (perhaps one day to be unique per request) for a DataSet.
DTYPE : str
    DataSet dtype field.
STYPE : str
    DataSet stype field.
API_RESP_HDRS : str
    DataSet api response headers field.
OUR_HDRS : str
    DataSet our headers field.
COLS : str
    DataSet cols field.
DATA : str
    DataSet data field.
COL_TYPE : str
    DataSet column type field.

TYPE_TO_DATE_FORMAT : dict
    Dictionary mapping (dtype, period code) -> date format
    - dtype is a string
    - period code is a string such as "M" or "D"
    - date format is a strftime-formatted string
"""

# request methods
GET = 'GET'
POST = 'POST'

# dtypes
TIME_SERIES = 'time series'
GEOGRAPHIC = 'geographic'
AGE = 'age'

# stypes
SECOND = 'S'
MINUTE = 'Min'
HOUR = 'H'
DAY = 'D'
BEG_MONTH = 'MS'
END_MONTH = 'M'
QUARTER = 'Q'
BEG_YEAR = 'YS'
END_YEAR = 'Y'
POSTAL_CODE = 'postal code'

# Data Fetch Request Fields
API_ID = 'api_id'
API_IDS = 'api_ids'

# separates parts of subprocess response
SUB_PROC_RESP_SEP = '|||'

# DataSet fields
NAME = 'name'
DESCR = 'descr'
TAG = 'tag'
DTYPE = 'dtype'
STYPE = 'stype'
API_RESP_HDRS = 'api_resp_hdrs'
OUR_HDRS = 'our_hdrs'
COLS = 'cols'
DATA = 'data'
COL_TYPE = 'type'

STRIP_NAN = 'strip_nan'


TYPE_TO_DATE_FORMAT = {
    (TIME_SERIES, DAY): '%Y-%m-%d',
    (TIME_SERIES, BEG_MONTH): '%Y-%m',
    (TIME_SERIES, END_MONTH): '%Y-%m',
    (TIME_SERIES, QUARTER): '%Y-%m',
    (TIME_SERIES, BEG_YEAR): '%Y',
    (TIME_SERIES, END_YEAR): '%Y'
}

# Pandas constants
PANDAS_COL_AXIS = 1
