# Copyright © 2020 API MixMaster LLC. All rights reserved.

"""
Perform operations on a joined dataset.
"""
import pandas as pd

from source.data_set import DataSet
from source.spec import Spec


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

    _remove_nan_rows(ds)

    _format_columns(ds, spec.col_formats)

    _rename_columns(ds, spec.col_renames)

    _rename_title(ds, spec.title)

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
    ds.data = _remove_nan_from_top(ds.data)
    ds.data = _remove_nan_from_bottom(ds.data)


def _remove_nan_from_top(df: pd.DataFrame) -> pd.DataFrame:
    """
    Remove rows with NaN from the top of the DataFrame until a row
    is reached without a NaN entry.
    """
    for index, row in df.iterrows():
        if row.isnull().values.any():
            df = df.drop(index)
            continue

        return df


def _remove_nan_from_bottom(df: pd.DataFrame) -> pd.DataFrame:
    """
    Remove rows with NaN from the bottom of the DataFrame until a row
    is reached without a NaN entry.
    """
    reversed_df = df[::-1]
    reversed_df = _remove_nan_from_top(reversed_df)
    return reversed_df[::-1]
