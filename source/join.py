# Copyright © 2020 API MixMaster LLC. All rights reserved.
"""
Methods for joining two datasets.
"""
from functools import reduce
from typing import List

import pandas as pd

from source.data_set import DataSet, Col, SOURCE
from source.exceptions import DTypeMismatchError, STypeMismatchError
from source.key_maker import get_common_pk_nm

SIMPLE = 'simple'
METHOD = 'method'


def join(data_sets: List[DataSet]) -> DataSet:
    """
    Joins any number datasets of like dtype and stype.

    Parameters
    ----------
    data_sets : List[DataSet]
        One of the DataSets to be joined.

    Returns
    -------
    DataSet
        A new DataSet resulting from the join.
    """
    if len(data_sets) == 1:
        return data_sets[0]

    _validate_join(data_sets)

    data_frames = [ds.data for ds in data_sets]
    join_key = get_common_pk_nm(data_sets[0].dtype, data_sets[0].stype)
    merged_df = reduce(lambda l, r: _merge(l, r, join_key), data_frames)

    name = " + ".join(ds.name for ds in data_sets)
    descr = " + ".join(ds.descr for ds in data_sets)

    cols = [Col(name=col_nm,
                type_=merged_df[col_nm].dtype.name,
                footnotes={SOURCE: 'mock'})
            for col_nm in list(merged_df)]

    ds = DataSet.from_join(name=name,
                           descr=descr,
                           dtype=data_sets[0].dtype,
                           stype=data_sets[0].stype,
                           cols=cols,
                           df=merged_df)

    return ds


def _validate_join(data_sets: List[DataSet]):
    dtype = data_sets[0].dtype
    stype = data_sets[0].stype
    if any(dtype != ds.dtype for ds in data_sets):
        names = [ds.name for ds in data_sets]
        raise DTypeMismatchError(f"Could not join the DataSets {names} due to"
                                 f"mismatch in dtypes.")

    if any(stype != ds.stype for ds in data_sets):
        names = [ds.name for ds in data_sets]
        raise STypeMismatchError(f"Could not join DataSets {names} due to "
                                 f"mismatch in stypes.")


def _merge(df1: pd.DataFrame,
           df2: pd.DataFrame,
           join_key: str) -> pd.DataFrame:
    """
    Merge two DataFrames
    """
    return pd.merge(
        left=df1,
        right=df2,
        how='outer',
        on=join_key
    )
