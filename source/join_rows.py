from typing import List
import pandas as pd

from source.data_set import DataSet
from aql.spec import Spec


def perform_row_joins(dss: List[DataSet], spec: Spec):
    for rj in spec.row_joins:
        dss = join_rows(dss, rj)

    return dss


def join_rows(dss: List[DataSet], tags: List[str]) -> List[DataSet]:
    rj_dss, dss = _split(dss, tags)
    rj_ds = _concat(rj_dss)
    dss.append(rj_ds)
    return dss


def _split(dss: List[DataSet],
           tags: List[str]) -> (List[DataSet], List[DataSet]):
    return ([ds for ds in dss if ds.tag in tags],
            [ds for ds in dss if ds.tag not in tags])


def _concat(dss) -> DataSet:
    return DataSet(
        name=" + ".join(ds.name for ds in dss),
        descr=" + ".join(ds.descr for ds in dss),
        cols=dss[0].cols,
        df=pd.concat([ds.data for ds in dss], ignore_index=True)
    )
