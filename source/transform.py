# Copyright 2020 API MixMaster LLC. All rights reserved.
import pandas as pd


from source.data_set import DataSet

FLOAT64 = 'float64'
INT64 = 'int64'
PANDAS_INT64 = 'Int64'
DIFF = 'diff'
DEF_ORIGIN = 'start_day'
DEF_DOWNSAMPLE = 'mean'
DEF_DOWNSAMPLE_FALLBACK = 'first'
DEF_DOWNSAMPLE_TYPE = FLOAT64
FFILL = 'ffill'
DEF_UPSAMPLE = FFILL
YEAR_BEGIN_OFFSET = pd.tseries.offsets.YearBegin(1)


def type_ds(ds: DataSet, type_: str) -> DataSet:
    """
    Casts all columns of a DataSet to a single type.
    New DS
    """
    for col in ds.cols:
        col.type_ = type_
    if type_ in (FLOAT64, INT64, PANDAS_INT64):
        # remove non-numeric entries in a column
        # Q: should this removal be an AQL option?
        # Q: should this removal be added to Column footnotes?
        for col_nm in ds.data:
            ds.data = ds.data[pd.to_numeric(
                ds.data[col_nm], errors='coerce'
            ).notnull()]
        # There is a Pandas bug with converting strings to Int64.
        # The workaround we use here was suggested in this StackOverflow answer
        # https://stackoverflow.com/a/60024263/9725898
        # which has links to more information on the bug.
        # TODO: seek less kludgy work-around and/or check if pandas fixed this
        ds.data = ds.data.astype(FLOAT64)
    ds.data = ds.data.astype(type_)
    return ds


def format_ds(ds: DataSet, fmt: str) -> DataSet:
    """
    Applies a format to all columns in a DataSet.
    New DS
    """
    for col_nm in ds.data:
        ds.data[col_nm] = ds.data[col_nm].map(lambda x: f'{x:{fmt}}')
        col = ds.get_col(col_nm)
        col.type_ = 'object'
    return ds
