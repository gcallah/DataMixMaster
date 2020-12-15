"""
Perform operations on a joined dataset.
"""
from source.data_set import DataSet
from source.spec import Spec


def post_process(ds: DataSet, spec: Spec) -> DataSet:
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

    _format_columns(ds, spec.col_formats)

    _rename_columns(ds, spec.col_renames)

    _rename_title(ds, spec.title)

    _remove_nan_rows(ds)

    return ds


def _format_columns(ds, col_formats: dict):
    """
    Apply string formatting to columns.
    """
    if not col_formats:
        return

    for col_nm, fmt in col_formats.items():
        ds.data[col_nm] = ds.data[col_nm].map(lambda x: f'{x:{fmt}}')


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
