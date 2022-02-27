# Copyright © 2020 API MixMaster LLC. All rights reserved.
"""
Contains methods for reducing DataSets.
"""

import functools

from itertools import groupby
from typing import List

from exceptions.exceptions import (
    DTypeMismatchError, STypeMismatchError,
    BadQueryError
)
from datasource.col import Col
from dataset.data_set import DataSet


def reduce(dss: List[DataSet], tags: List[str], func: str):
    """
    Performs a reducing operation across tables resulting in a single DataSet.
    """
    _validate(dss)
    rd_dss, dss = _split(dss, tags)
    dss.append(functools.reduce(_reduce2(func), rd_dss))
    return dss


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


def _split(dss: List[DataSet],
           tags: List[str]) -> (List[DataSet], List[DataSet]):
    """
    Takes a list of DataSets. Sorts them into two lists: the left list contains
    those with tags in the tags parameter.
    """
    return ([ds for ds in dss if ds.tag in tags],
            [ds for ds in dss if ds.tag not in tags])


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
            cols=reduce_cols(ds1.cols + ds2.cols),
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


def reduce_cols(cols: List[Col]) -> List[Col]:
    """
    Deduplicates columns with the same name.

    For columns with the same name, but with different footnotes, there will be
    a single result column of that name and all unique footnotes will be
    preserved.
    """
    return [_dedup_group(g) for g in _group_cols_by_nm(cols)]


def _group_cols_by_nm(cols: List[Col]) -> List[List[Col]]:
    """
    Groups columns by name into a list of lists.
    """
    cols = sorted(cols, key=lambda col: col.name)
    return [list(g) for k, g in groupby(cols, key=lambda col: col.name)]


def _dedup_group(group: List[Col]) -> Col:
    """
    Deduplicates a list of columns with the same name.
    """
    return functools.reduce(lambda x, y: _dedup2(x, y), group)


def _dedup2(x: Col, y: Col) -> Col:
    """
    Deduplicates a two of columns with the same name.
    """
    if x.type_ != y.type_:
        raise BadQueryError(f"Columns named {x.name} can't be reduced:"
                            f"incompatible data types {x.type_} and {y.type_}")
    for k in {**x.footnotes, **y.footnotes}:
        vals = filter(lambda v: v is not None,
                      [x.footnotes.get(k), y.footnotes.get(k)])
        val = " + ".join(vals)
        x.footnotes[k] = val
    return x
