# Copyright © 2020-2021 API MixMaster LLC. All rights reserved.

"""
Perform operations on a joined dataset.
"""
from source.data_set import DataSet
from aql.spec import Spec
from source.transform import strip_nan


def post_process(ds: DataSet, spec: Spec) -> DataSet:
    """
    Perform operations on a joined dataset.

    Parameters
    ----------
    ds : DataSet
    spec : Spec

    Returns
    -------
    DataSet
    """
    strip_nan(ds)

    retitle(ds, spec.title)

    return ds


def retitle(ds: DataSet,
            title: str):
    """
    Rename the DataSet (if a title is given).
    """
    if title:
        ds.name = title
    return ds
