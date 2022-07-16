# Copyright 2020 API MixMaster LLC. All rights reserved.
"""
This module is used by AQL to generate new DataSets from existing
DataSets based upon executing AQL commands.
We always want a "brand new" DataSet back... for now, a deepcopy.
"""
from copy import deepcopy

import datasource.freq as frq
import datasource.time_fmts as tfmt
import report.data_set as ds

FILTER_NAN = 'strip_nan'
TEST_FILTER = FILTER_NAN


def _new_ds(dset: ds.DataSet):
    """
    Just in case we don't use deepcopy one day...
    """
    return deepcopy(dset)


def format_cols(dset: ds.DataSet, fmt: str) -> ds.DataSet:
    """
    Applies a format to all columns in a DataSet.
    """
    dset = _new_ds(dset)
    dset.format_cols(fmt)
    return dset


def retype_cols(dset: ds.DataSet, new_type: str) -> ds.DataSet:
    """
    Casts all columns of a DataSet to a single type.
    """
    dset = _new_ds(dset)
    dset.retype_cols(new_type)
    return dset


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


def sort(dset: ds.DataSet, order: str):
    """
    Sort a DataSet.
    """
    dset = _new_ds(dset)
    dset.sort(order)
    return dset


def rename_col(dset: ds.DataSet, old_nm: str, new_nm: str) -> ds.DataSet:
    """
    Rename a DataSet column.
    """
    dset = _new_ds(dset)
    dset.rename_col(old_nm, new_nm)
    return dset


def resample(dset: ds.DataSet,
             period: str,
             func: str = None,
             origin: str = ds.DEF_ORIGIN,
             label: str = None,
             closed: str = None) -> ds.DataSet:
    """
    Resample DataSet.
    New DS
    """
    dset = _new_ds(dset)
    diff = tfmt.freq_diff(dset.get_time_unit(),
                          dset.get_time_freq(),
                          period[frq.UNIT_LOC],
                          int(period[frq.FREQ_LOC]))
    if diff < 0:
        # customers requested more features for s2l
        dset.shorter_time_to_longer(period, func, origin, label, closed)
    elif diff > 0:
        # than they have for l2s, thus fewer params here:
        dset.longer_time_to_shorter(period, func, origin)
    if tfmt.is_isodate(origin):
        dset.shift_align_origin(origin)
    return dset


"""
The _filter functions do *not* need to generate a new dataset, since they are
used by post_filter() which does.
"""


def _filter_nan(dset: ds.DataSet):
    dset.strip_nan()
    return dset


VALID_FILTERS = [FILTER_NAN]


def is_valid_filter(ds_filter):
    return ds_filter in VALID_FILTERS


FILTERS = {
    FILTER_NAN: _filter_nan
}


def post_filter(dset: ds.DataSet, filt: str):
    """
    Filters out DataSet rows post join.
    """
    assert filt in FILTERS
    dset = _new_ds(dset)
    return FILTERS[filt](dset)
