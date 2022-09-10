
"""
Functions to deal with the primary key of a dataset.
"""
import pandas as pd

import datasource.dtype as dtyp
import datasource.time_fmts as tfmt

# db field name:
PK_NM = 'pk_nm'
PK_FMT = 'pk_fmt'
DEF_PK_NM = 'date'

# key types:
KEY_TYPE = 'key_type'
DISCOVER = 'DISC'
BY_COL_NM = 'BY_NAME'
MULTI_COL_DATE = 'MULTI_COL'
NO_OP = 'NO_OP'  # This means special handling for this key.
DEF_KEY_TYPE = DISCOVER

KEY_TYPES = [DISCOVER, BY_COL_NM, MULTI_COL_DATE]


def is_valid_key_type(key_type):
    return key_type in KEY_TYPES


KEY_TYPE_MAP = {
    DISCOVER: 'Use AI to discover the key.',
    BY_COL_NM: 'Get the primary key by column name.',
    MULTI_COL_DATE: 'The key stretches across several date columns.',
}


def get_key_type_map():
    return KEY_TYPE_MAP


#  a dict mapping (dtype, freq) to the standard API primary key name
#   for that dtype and freq
_TYPE_TO_PRIMARY_KEY = {
    (dtyp.TIME_SERIES, tfmt.DAY): DEF_PK_NM,
    (dtyp.TIME_SERIES, tfmt.WEEK): DEF_PK_NM,
    (dtyp.TIME_SERIES, tfmt.BEG_MONTH): DEF_PK_NM,
    (dtyp.TIME_SERIES, tfmt.END_MONTH): DEF_PK_NM,
    (dtyp.TIME_SERIES, tfmt.QUARTER): DEF_PK_NM,
    (dtyp.TIME_SERIES, tfmt.BEG_YEAR): DEF_PK_NM,
    (dtyp.TIME_SERIES, tfmt.END_YEAR): DEF_PK_NM,
    (dtyp.GEOGRAPHIC, dtyp.POSTAL_CODE): dtyp.POSTAL_CODE,
    (dtyp.AGE, tfmt.END_YEAR): dtyp.AGE
}


def get_common_pk_nm(dtype=dtyp.TIME_SERIES, freq=tfmt.BEG_MONTH) -> str:
    """
    This func name is too long, and the meaning of "common" unclear.
    But I don't want to change lots of code all at once, so this exists as
    a pass-through that should go away.
    """
    return get_pk_nm(dtype=dtype, freq=freq)


def get_pk_nm(dtype=dtyp.TIME_SERIES, freq=tfmt.BEG_MONTH) -> str:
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


def pk_by_col_nm(col_nm: str, df: pd.DataFrame):
    """
    Set col with col_nm as the DataFrame's index.
    """
    print('trying to set index')
    return df.set_index(col_nm)
