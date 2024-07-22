
"""
Functions to deal with the primary key of a dataset.
"""
from common.api_consts import (
    AGE, BY_COL_NM, DEF_PK_NM, GEOGRAPHIC,
    MULTI_COL_DATE, POSTAL_CODE, TIME_SERIES
)
import backendcore.common.time_fmts as tfmt

KEY_TYPES = [BY_COL_NM, MULTI_COL_DATE]


def is_valid_key_type(key_type):
    return key_type in KEY_TYPES


KEY_TYPE_MAP = {
    BY_COL_NM: 'Get the primary key by column name.',
    MULTI_COL_DATE: 'The key stretches across several date columns.',
}


def get_key_type_map():
    return KEY_TYPE_MAP


#  a dict mapping (dtype, freq) to the standard API primary key name
#   for that dtype and freq
_TYPE_TO_PRIMARY_KEY = {
    (TIME_SERIES, tfmt.DAY): DEF_PK_NM,
    (TIME_SERIES, tfmt.WEEK): DEF_PK_NM,
    (TIME_SERIES, tfmt.BEG_MONTH): DEF_PK_NM,
    (TIME_SERIES, tfmt.END_MONTH): DEF_PK_NM,
    (TIME_SERIES, tfmt.QUARTER): DEF_PK_NM,
    (TIME_SERIES, tfmt.BEG_YEAR): DEF_PK_NM,
    (TIME_SERIES, tfmt.END_YEAR): DEF_PK_NM,
    (GEOGRAPHIC, POSTAL_CODE): POSTAL_CODE,
    (AGE, tfmt.END_YEAR): AGE
}


def get_default_pk_nm(dtype=TIME_SERIES, freq=tfmt.BEG_MONTH) -> str:
    """
    Returns the default primary key name for a data set of the given type.

    Parameters
    ----------
    dtype : str
        the datatype
    freq : str
        the frequency

    Returns
    -------
    str
        The name of the DataSet's primary key.
        We don't handle anything other than time series for now!
    """
    return DEF_PK_NM
