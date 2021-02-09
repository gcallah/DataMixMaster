# Copyright © 2021 API MixMaster LLC. All rights reserved.
"""
Contains methods used in vertically joining DataSets.
"""

from typing import List
import pandas as pd

from source.data_set import DataSet
from aql.spec import Spec


def perform_row_joins(dss: List[DataSet], spec: Spec):
    """
    Vertically joins DataSets according to the AQL spec.
    """
    for rj in spec.row_joins:
        dss = join_rows(dss, rj)

    return dss


def join_rows(dss: List[DataSet], tags: List[str]) -> List[DataSet]:
    """
    Vertically joins any DataSet with a tag in the tags list. Other DataSets
    are returned unaffected.
    """
    rj_dss, dss = _split(dss, tags)
    rj_ds = _concat(rj_dss)
    dss.append(rj_ds)
    return dss


def _split(dss: List[DataSet],
           tags: List[str]) -> (List[DataSet], List[DataSet]):
    """
    Takes a list of DataSets. Sorts them into two lists: the left list contains
    those with tags in the tags parameter.
    """
    return ([ds for ds in dss if ds.tag in tags],
            [ds for ds in dss if ds.tag not in tags])


def _concat(dss: List[DataSet]) -> DataSet:
    """
    Vertically joins a list of DataSets.
    """
    return DataSet(
        name=" + ".join(ds.name for ds in dss),
        descr=" + ".join(ds.descr for ds in dss),
        cols=dss[0].cols,
        df=pd.concat([ds.data for ds in dss], ignore_index=True)
    )
