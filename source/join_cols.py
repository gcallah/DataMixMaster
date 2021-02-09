# Copyright © 2020-2021 API MixMaster LLC. All rights reserved.
"""
Methods for horizontally joining two datasets.
"""
from functools import reduce
from typing import List

import pandas as pd

from source.data_set import DataSet
from exceptions.exceptions import DTypeMismatchError, STypeMismatchError
from source.key.name import get_common_pk_nm

SIMPLE = 'simple'
METHOD = 'method'


def join_cols(data_sets: List[DataSet]) -> DataSet:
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

    return reduce(lambda l, r: _merge(l, r), data_sets)


def _validate_join(data_sets: List[DataSet]):
    """
    Validate that all the to-be-joined data sets have like dtype and stype.
    """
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


def _merge(ds1: DataSet,
           ds2: DataSet) -> DataSet:
    """
    Merge two DataFrames
    """
    join_key = get_common_pk_nm(ds1.dtype, ds2.stype)

    df = pd.merge(
        left=ds1.data,
        right=ds2.data,
        how='outer',
        on=join_key
    )

    cols = ds1.cols + ds2.cols

    return DataSet(
        name=f'{ds1.name} + {ds2.name}',
        descr=f'{ds1.descr} + {ds2.descr}',
        dtype=ds1.dtype,
        stype=ds1.stype,
        our_hdrs=None,
        api_resp_hdrs=None,
        cols=cols,
        df=df
    )
