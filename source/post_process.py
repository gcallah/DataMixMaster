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

    _rename_columns(ds, col_renames)

    _rename_title(ds, title)

    _remove_nan_rows(ds)

    return ds


def _rename_columns(ds: DataSet,
                    col_renames: dict):
    """
    Rename the DataSet's columns.
    """
    if not col_renames:
        return

    ds.data = ds.data.rename(columns=col_renames)

    for col in ds.cols:
        if col.name in col_renames:
            col.name = col_renames[col.name]


def _rename_title(ds: DataSet,
                  title: str):
    """
    Rename the DataSet (if a title is given).
    """
    if title:
        ds.name = title


def _remove_nan_rows(ds: DataSet):
    """
    Remove rows with NaN entries.
    """
    head_row = ds.data.head(1)
    if head_row.isnull().values.any():
        ds.data = ds.data.drop(head_row.index)

    tail_row = ds.data.tail(1)
    if tail_row.isnull().values.any():
        ds.data = ds.data.drop(tail_row.index)
