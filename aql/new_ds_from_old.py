# Copyright 2020 API MixMaster LLC. All rights reserved.
"""
This module is used by AQL to generate new DataSets from existing
DataSets based upon AQL's needs.
We always want a "brand new" DataSet back... for now, a deepcopy.
"""
from copy import deepcopy

import source.data_set as ds


def _new_ds(dset: ds.DataSet):
    """
    Just in case we don't use deepcopy one day...
    """
    return deepcopy(dset)


def select_rows(dset: ds.DataSet, cond: str) -> ds.DataSet:
    """
    Generates a new DataSet from an old one, where the
    new one has only the rows of the old one that meet
    `cond`.
    """
    dset = _new_ds(dset)
    dset.select_rows(cond)
    return dset


def select_col(dset: ds.DataSet, name: str) -> ds.DataSet:
    """
    Generates a new DataSet from an old one, where the
    new one has only the cols of the old one that have
    name `name`.
    """
    dset = _new_ds(dset)
    dset.select_col(name)
    return dset


def rename_col(dset: ds.DataSet, old_nm: str, new_nm: str) -> ds.DataSet:
    """
    Rename a DataSet column.
    """
    dset = _new_ds(dset)
    dset.rename_col(old_nm, new_nm)
    return dset
