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

    return ds


def _rename_columns(ds, col_renames):
    if not col_renames:
        return

    ds.data = ds.data.rename(columns=col_renames)

    for col in ds.cols:
        if col.name in col_renames:
            col.name = col_renames[col.name]


def _rename_title(ds, title):
    if title:
        ds.name = title
