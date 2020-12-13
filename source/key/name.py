# Copyright © 2020 API MixMaster LLC. All rights reserved.
"""
This file is for getting a common name for the DataSet's primary key.
"""

import pandas as pd

from source.common import (
    TIME_SERIES, DAILY, MONTHLY, YEARLY, GEOGRAPHIC,
    POSTAL_CODE, AGE
)

DATE = 'date'

#  a dict mapping (dtype, stype) to the standard API primary key name
#   for that dtype and stype
_TYPE_TO_PRIMARY_KEY = {
    (TIME_SERIES, DAILY): DATE,
    (TIME_SERIES, MONTHLY): DATE,
    (TIME_SERIES, YEARLY): DATE,
    (GEOGRAPHIC, POSTAL_CODE): POSTAL_CODE,
    (AGE, YEARLY): AGE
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

    if dtype in (TIME_SERIES, AGE):
        common_pk_nm = _TYPE_TO_PRIMARY_KEY[(dtype, stype[1])]
    else:
        common_pk_nm = _TYPE_TO_PRIMARY_KEY[(dtype, stype)]

    return common_pk_nm


def name_index(dtype: str, stype: str, df: pd.DataFrame):
    nm = get_common_pk_nm(dtype, stype)
    return df.index.rename(nm)
