"""
Methods for joining two datasets.
"""
import pandas as pd

from source.data_set import DataSet
from source.common import TYPE_TO_PRIMARY_KEY
from source.exceptions import DTypeMismatchError, STypeMismatchError


def simple_join(ds1: DataSet, ds2: DataSet) -> DataSet:
    """
    Joins two datasets of like dtype and stype.

    Parameters
    ----------
    ds1 : DataSet
        One of the DataSets to be joined.
    ds2 : DataSet
        The other DataSet to be joined.

    Returns
    -------
    DataSet
        A new DataSet resulting from the join.
    """
    _validate_simple_join(ds1, ds2)

    join_key = TYPE_TO_PRIMARY_KEY[(ds1.dtype, ds1.stype[1])]
    merged_df = pd.merge(ds1.data, ds2.data, how='outer', on=join_key)

    ds = DataSet.from_join(name=ds1.name + " + " + ds2.name,
                           descr=ds1.descr + " + " + ds2.descr,
                           dtype=ds1.dtype,
                           stype=ds1.stype,
                           df=merged_df)

    return ds


def _validate_simple_join(ds1, ds2):
    if ds1.dtype != ds2.dtype:
        raise DTypeMismatchError(f"Could not join the APIs due to mismatch"
                                 f" in dtypes:"
                                 f" {ds1.dtype} and {ds2.dtype}.")

    if ds1.stype != ds2.stype:
        raise STypeMismatchError(f"Could not join APIs due to mismatch in"
                                 f" stypes: {ds1.stype} and {ds2.stype}.")
