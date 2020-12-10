# Copyright © 2020 API MixMaster LLC. All rights reserved.
"""
Constants that are used throughout the program.

Attributes
----------
TIME_SERIES : str
    A dtype.
GEOGRAPHIC : str
    A dtype.
AGE : str
    A dtype.

DAILY : str
    A time series stype.
MONTHLY : str
    A time series stype.
YEARLY : str
    A time series stype.
POSTAL_CODE : str
    A geographic stype. Also the standard primary key name for postal codes.

SUB_PROC_RESP_SEP : str
    Separates the subprocess's response code from the response content.
"""

# dtypes
TIME_SERIES = 'time series'
GEOGRAPHIC = 'geographic'
AGE = 'age'

# stypes
DAILY = 'D'
MONTHLY = 'M'
YEARLY = 'Y'
POSTAL_CODE = 'postal code'

# separates parts of subprocess response
SUB_PROC_RESP_SEP = '|||'

# DataSet fields
NAME = 'name'
DESCR = 'descr'
DTYPE = 'dtype'
STYPE = 'stype'
API_RESP_HDRS = 'api_resp_hdrs'
OUR_HDRS = 'our_hdrs'
COLS = 'cols'
DATA = 'data'
COL_TYPE = 'type'
