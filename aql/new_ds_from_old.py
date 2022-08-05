# Copyright 2020 API MixMaster LLC. All rights reserved.
"""
This module is used by AQL to generate new DataSets from existing
DataSets based upon executing AQL commands.
We always want a "brand new" DataSet back... for now, a deepcopy.
"""
import report.data_set as ds


def select_rows(dset: ds.DataSet, cond: str) -> ds.DataSet:
    """
    Generates a new DataSet from an old one, where the
    new one has only the rows of the old one that meet
    `cond`.
    """
    dset = ds.new_ds(dset)
    dset.select_rows(cond)
    return dset


def select_col(dset: ds.DataSet, name: str) -> ds.DataSet:
    """
    Generates a new DataSet from an old one, where the
    new one has only the cols of the old one that have
    name `name`.
    """
    dset = ds.new_ds(dset)
    dset.select_col(name)
    return dset


def sort(dset: ds.DataSet, order: str):
    """
    Sort a DataSet.
    """
    dset = ds.new_ds(dset)
    dset.sort(order)
    return dset


def rename_col(dset: ds.DataSet, old_nm: str, new_nm: str) -> ds.DataSet:
    """
    Rename a DataSet column.
    """
    dset = ds.new_ds(dset)
    dset.rename_col(old_nm, new_nm)
    return dset
