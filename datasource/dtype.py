"""
dtype.py: manages use of data types.
By which we mean what sort of data series is this.
"""

# types of data series:
DTYPE = "dtype"

# types of DataSets:
GEOGRAPHIC = 'geographic'
AGE = 'age'
TIME_SERIES = 'time series'
DATE = 'Date'
POSTAL_CODE = 'postal code'

VALID_DTYPES = [GEOGRAPHIC, AGE, TIME_SERIES, DATE, POSTAL_CODE]


def is_valid_dtype(dtype: str):
    return dtype in VALID_DTYPES


def get_valid_dtypes():
    return VALID_DTYPES
