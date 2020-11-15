"""
Perform operations on a joined dataset.
"""
from source.data_set import DataSet


def post_process(ds: DataSet, col_renames: dict) -> DataSet:
    """
    Perform operations on a joined dataset.

    Parameters
    ----------
    ds : DataSet
    col_renames : dict

    Returns
    -------
    DataSet
    """
    if not col_renames:
        return ds

    ds.data = ds.data.rename(columns=col_renames)
    return ds
