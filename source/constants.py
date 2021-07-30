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

POSTAL_CODE : str
    A geographic stype. Also the standard primary key name for postal codes.

SUB_PROC_RESP_SEP : str
    Separates the subprocess's response code from the response content.
"""

# request methods
GET = 'GET'
POST = 'POST'

# dtypes
TIME_SERIES = 'time series'
GEOGRAPHIC = 'geographic'
AGE = 'age'

# stypes
POSTAL_CODE = 'postal code'

# Data Fetch Request Fields
API_ID = 'api_id'
API_IDS = 'api_ids'

# separates parts of subprocess response
SUB_PROC_RESP_SEP = '|||'

STRIP_NAN = 'strip_nan'

# Pandas constants
PANDAS_COL_AXIS = 1
