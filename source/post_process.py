"""
Perform operations on a joined dataset.
"""
from source.data_set import DataSet


def post_process(ds: DataSet,
                 col_renames: dict = None,
                 title: str = None) -> DataSet:
    """
    Perform operations on a joined dataset.

    Parameters
    ----------
    ds : DataSet
    col_renames : dict
    title : str

    Returns
    -------
    DataSet
    """
    if col_renames:
        ds.data = ds.data.rename(columns=col_renames)

    if title:
        ds.name = title

    return ds
