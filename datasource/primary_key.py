
"""
Functions to deal with the primary key of a dataset.
"""
import pandas as pd

import datasource.dtype as dtyp
import datasource.time_fmts as tfmt

# key types:
KEY_TYPE = 'key_type'
DISCOVER = 1
BY_COL_NM = 2
MULTI_COL_DATETIME = 3
NO_OP = 4  # This means special handling for this key.
DEF_KEY_TYPE = DISCOVER

KEY_TYPES = [DISCOVER, BY_COL_NM, MULTI_COL_DATETIME]


def is_valid_key_type(key_type):
    return key_type in KEY_TYPES


KEY_TYPE_MAP = {
    DISCOVER: 'Use AI to discover the key.',
    BY_COL_NM: 'Get the primary key by column name.',
    MULTI_COL_DATETIME: 'The key stretches across several date columns.',
}


def get_key_type_map():
    return KEY_TYPE_MAP


#  a dict mapping (dtype, stype) to the standard API primary key name
#   for that dtype and stype
_TYPE_TO_PRIMARY_KEY = {
    (dtyp.TIME_SERIES, tfmt.DAY): dtyp.DATE,
    (dtyp.TIME_SERIES, tfmt.WEEK): dtyp.DATE,
    (dtyp.TIME_SERIES, tfmt.BEG_MONTH): dtyp.DATE,
    (dtyp.TIME_SERIES, tfmt.END_MONTH): dtyp.DATE,
    (dtyp.TIME_SERIES, tfmt.QUARTER): dtyp.DATE,
    (dtyp.TIME_SERIES, tfmt.BEG_YEAR): dtyp.DATE,
    (dtyp.TIME_SERIES, tfmt.END_YEAR): dtyp.DATE,
    (dtyp.GEOGRAPHIC, dtyp.POSTAL_CODE): dtyp.POSTAL_CODE,
    (dtyp.AGE, tfmt.END_YEAR): dtyp.AGE
}


def get_common_pk_nm(dtype=dtyp.TIME_SERIES, stype=tfmt.BEG_MONTH) -> str:
    """
    This func name is too long, and the meaning of "common" unclear.
    But I don't want to change lots of code all at once, so this exists as
    a pass-through that should go away.
    """
    return get_pk_nm(dtype=dtype, stype=stype)


def get_pk_nm(dtype=dtyp.TIME_SERIES, stype=tfmt.BEG_MONTH) -> str:
    """
    Returns the primary key name for a data set of the given type.

    Parameters
    ----------
    dtype : str
        the datatype
    stype : str
        the subtype

    Returns
    -------
    str
        The name of the DataSet's primary key.
        We don't handle anything other than time series for now!
    """
    return dtyp.DATE


def pk_by_col_nm(col_nm: str, df: pd.DataFrame):
    """
    Set col with col_nm as the DataFrame's index.
    """
    return df.set_index(col_nm)
