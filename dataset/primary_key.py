
"""
Functions to deal with the primary key of a dataset.
"""
import pandas as pd

import dataset.constants as dsc
import common.time_fmts as tfmt

#  a dict mapping (dtype, stype) to the standard API primary key name
#   for that dtype and stype
_TYPE_TO_PRIMARY_KEY = {
    (dsc.TIME_SERIES, tfmt.DAY): dsc.DATE,
    (dsc.TIME_SERIES, tfmt.WEEK): dsc.DATE,
    (dsc.TIME_SERIES, tfmt.BEG_MONTH): dsc.DATE,
    (dsc.TIME_SERIES, tfmt.END_MONTH): dsc.DATE,
    (dsc.TIME_SERIES, tfmt.QUARTER): dsc.DATE,
    (dsc.TIME_SERIES, tfmt.BEG_YEAR): dsc.DATE,
    (dsc.TIME_SERIES, tfmt.END_YEAR): dsc.DATE,
    (dsc.GEOGRAPHIC, dsc.POSTAL_CODE): dsc.POSTAL_CODE,
    (dsc.AGE, tfmt.END_YEAR): dsc.AGE
}


def get_common_pk_nm(dtype: str, stype: str) -> str:
    """
    Returns the common primary key name for a DataSet of the given type.

    Parameters
    ----------
    dtype : str
        the datatype
    stype : str
        the subtype

    Returns
    -------
    str
        The common name of the DataSet's primary key.
    """
    if dtype in (dsc.TIME_SERIES, dsc.AGE):
        return _TYPE_TO_PRIMARY_KEY[(dtype, stype[1:])]
        # the following doesn't work but why?
        # return tfmt.get_date_fmt(stype)
    else:
        # should make this a call also
        return _TYPE_TO_PRIMARY_KEY[(dtype, stype)]


def pk_by_col_nm(col_nm: str, df: pd.DataFrame):
    """
    Set col with col_nm as the DataFrame's index.
    """
    return df.set_index(col_nm)
