# Copyright © 2020 API MixMaster LLC. All rights reserved.
"""
Contains methods for reducing DataSets.
"""

import functools

from typing import List

from exceptions.exceptions import DTypeMismatchError, STypeMismatchError
from source.data_set import DataSet, Col


def reduce(dss: List[DataSet], func: str):
    """
    Performs an reducing operation across tables resulting in a single DataSet.
    """
    _validate(dss)
    return functools.reduce(_reduce2(func), dss)


def _validate(data_sets: List[DataSet]):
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


def _reduce2(func):
    """
    Returns function that reduces two DataSets using the specified reduce func.
    """
    def inner(ds1: DataSet, ds2: DataSet):
        return DataSet(
            name=" + ".join([ds1.name, ds2.name]),
            descr=" + ".join([ds1.descr, ds2.descr]),
            dtype=ds1.dtype,
            stype=ds1.stype,
            cols=merge_cols(ds1.cols + ds2.cols),
            df=REDUCE_FUNC[func](ds1, ds2)
        )
    return inner


def _add_reduce(ds1: DataSet, ds2: DataSet):
    """
    Adds the entries of two DataSets.
    """
    return ds1.data.add(ds2.data, fill_value=0)


ADD = 'add'
REDUCE_FUNC = {
    ADD: _add_reduce
}


def merge_cols(cols: List[Col]):
    """
    Deduplicates columns with the same name.
    TODO: handle columns with the same name,
     but different type (should probably error), footnotes, etc.
    """
    return list(set(cols))
