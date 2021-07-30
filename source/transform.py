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
DEF_TYPE = FLOAT64
FFILL = 'ffill'
DEF_UPSAMPLE = FFILL
YEAR_BEGIN_OFFSET = pd.tseries.offsets.YearBegin(1)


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
