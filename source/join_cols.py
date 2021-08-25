# Copyright © 2020-2021 API MixMaster LLC. All rights reserved.
"""
Methods for horizontally joining two datasets.
"""
import functools
from typing import List

import pandas as pd
import werkzeug.exceptions as wz

import dataset.primary_key as pk
import source.data_set as ds

from exceptions.exceptions import DTypeMismatchError, STypeMismatchError

SIMPLE = 'simple'
METHOD = 'method'


def join_cols(data_sets: List[ds.DataSet]) -> ds.DataSet:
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
    return functools.reduce(lambda l, r: _merge(l, r), data_sets)


def _validate_join(data_sets: List[ds.DataSet]):
    """
    Validate that all the to-be-joined data sets have like dtype and stype.
    """
    dtype = data_sets[0].dtype
    stype = data_sets[0].stype
    if any(dtype != dset.dtype for dset in data_sets):
        names = [dset.name for dset in data_sets]
        raise DTypeMismatchError(f"Could not join the DataSets {names} due to"
                                 f"mismatch in dtypes.")
    if any(stype != dset.stype for dset in data_sets):
        names = [dset.name for dset in data_sets]
        raise STypeMismatchError(f"Could not join DataSets {names} due to "
                                 f"mismatch in stypes.")
    if _no_common_index(data_sets):
        raise wz.NotImplemented("This join is not yet implemented.")


def _merge(ds1: ds.DataSet,
           ds2: ds.DataSet) -> ds.DataSet:
    """
    Merge two DataFrames
    """
    join_key = pk.get_common_pk_nm(ds1.dtype, ds2.stype)
    _disamb_col_names(ds1, ds2)
    df = pd.merge(
        left=ds1.data,
        right=ds2.data,
        how='outer',
        on=join_key
    )
    cols = ds1.cols + ds2.cols
    return ds.DataSet(
        name=_get_merge_name(ds1, ds2),
        descr=_get_merge_descr(ds1, ds2),
        dtype=ds1.dtype,
        stype=ds1.stype,
        our_hdrs=None,
        api_resp_hdrs=None,
        cols=cols,
        df=df
    )


def _disamb_col_names(ds1: ds.DataSet, ds2: ds.DataSet):
    """
    Disambiguate column names.
    ----------
    ds1
    ds2

    Returns
    -------

    """
    for col in ds1.cols:
        if col.name in ds2.data:
            repeat_nm = col.name
            _rename_col(ds1, repeat_nm)
            _rename_col(ds2, repeat_nm)


def _rename_col(ds: ds.DataSet, old_col_nm: str):
    ds.rename_col(old_col_nm, old_col_nm + f" (from {ds.name})")


def _get_merge_name(ds1: ds.DataSet, ds2: ds.DataSet):
    if ds1.name != ds2.name:
        return f'{ds1.name} + {ds2.name}'
    return ds1.name


def _get_merge_descr(ds1: ds.DataSet, ds2: ds.DataSet):
    if ds1.descr != ds2.descr:
        return f'{ds1.descr} + {ds2.descr}'
    return ds1.descr


def _no_common_index(dss: List[ds.DataSet]) -> bool:
    indices = [dset.data.index for dset in dss]
    shared_idx = functools.reduce(
        lambda idx, other_idx: idx.intersection(other_idx),
        indices
    )
    return len(shared_idx) == 0
