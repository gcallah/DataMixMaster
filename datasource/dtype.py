"""
dtype.py: manages use of data types.
By which we mean what sort of data series is this.
"""

from common.api_consts import (
    AGE, DATE, GEOGRAPHIC, POSTAL_CODE, TIME_SERIES
)

VALID_DTYPES = [GEOGRAPHIC, AGE, TIME_SERIES, DATE, POSTAL_CODE]


def is_valid_dtype(dtype: str):
    return dtype in VALID_DTYPES


def get_valid_dtypes():
    return VALID_DTYPES
