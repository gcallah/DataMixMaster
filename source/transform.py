# Copyright © 2020 API MixMaster LLC. All rights reserved.
import pandas as pd

from typing import Callable

from exceptions.exceptions import UnknownPostFilterKind
from source.constants import (
    STRIP_NAN, TIME_SERIES, QUARTER, END_MONTH, DAY,
    HOUR, MINUTE, SECOND, END_YEAR, WEEK
)
from source.data_set import DataSet, ASC

FLOAT64 = 'float64'
INT64 = 'int64'
PANDAS_INT64 = 'Int64'
DIFF = 'diff'
DEF_ORIGIN = 'start_day'
DEF_DOWNSAMPLE = 'mean'
DEF_DOWNSAMPLE_FALLBACK = 'first'
FFILL = 'ffill'
DEF_UPSAMPLE = FFILL
YEAR_BEGIN_OFFSET = pd.tseries.offsets.YearBegin(1)


def select_rows(ds: DataSet, cond: str) -> DataSet:
    """
    Selects a DataSet's rows meeting a condition.
    """
    ds.data = ds.data.query(cond)
    return ds


def select_col(ds: DataSet, name: str) -> DataSet:
    """
    Returns a function that selects columns from a DataSet.
    """
    ds.cols = [col for col in ds.cols if col.name == name]
    # TODO: custom exception when not one matching col
    ds.data = ds.data[[name]]
    return ds


def type_ds(ds: DataSet, type_: str) -> DataSet:
    """
    Casts all columns of a DataSet to a single type.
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


def resample(ds: DataSet,
             freq: str,
             func: str = None,
             origin: str = None,
             label: str = None,
             closed: str = None) -> DataSet:
    """
    Resample DataSet.
    """
    diff = _freq_diff(ds.stype, freq)
    if diff < 0:
        ds = _downsample(ds, freq, func, origin, label, closed)
    elif diff > 0:
        ds = _upsample(ds, freq, func)
    ds.stype = freq
    return ds


def format_ds(ds: DataSet, fmt: str) -> DataSet:
    """
    Applies a format to all columns in a DataSet.
    """
    for col_nm in ds.data:
        ds.data[col_nm] = ds.data[col_nm].map(lambda x: f'{x:{fmt}}')
        col = ds.get_col(col_nm)
        col.type_ = 'object'
    return ds


def rename_col(ds: DataSet,
               col_nm: str,
               new_nm: str) -> DataSet:
    """
    Rename a DataSet column.
    """
    col = ds.get_col(col_nm)
    col.name = new_nm
    ds.data = ds.data.rename(columns={col_nm: new_nm})
    return ds


def shift_index(ds: DataSet, shift: str) -> DataSet:
    """
    Adds shift amount to index.
    """
    ds.data.index = ds.data.index + pd.Timedelta(value=int(shift[0]),
                                                 unit=shift[1])
    return ds


def _freq_diff(stype1: str, stype2: str) -> int:
    """
    Returns
    -------
    int
        positive if stype1 is less detailed than stype2
            (e.g. stype1 = '1M', stype2 = '1D')
        negative if stype1 is more detailed than stype2
            (e.g. stype1 = '1S', stype2 = '1Y')
        0 if they are of equal detail
    """
    period_size_1 = _period_size(stype1)
    period_size_2 = _period_size(stype2)
    return period_size_1 - period_size_2


def _period_size(stype: str) -> int:
    # TODO: find a more accurate way of comparing period sizes
    period_size_map = \
        {SECOND: 1,
         MINUTE: 60,
         HOUR: 360,
         DAY: 8640,  # D ~ 360*24
         WEEK: 60480,  # W ~ 360*24*7
         END_MONTH: 267840,  # M ~ 360*24*31
         QUARTER: 803520,  # Q ~ 360*24*31*3
         END_YEAR: 3153600}  # Y ~ 360*24*365
    n = int(stype[0])
    key = stype[1]
    return n * period_size_map[key]


def _downsample(ds: DataSet,
                freq: str,
                func: str,
                origin: str = None,
                label: str = None,
                closed: str = None) -> DataSet:
    """
    Resample a DataSet from a higher frequency to a lower frequency. One
    function is applied across all columns of the DataSet.
    """
    if not func:
        return _default_downsample(ds, freq)
    ds.data = ds.data.resample(
        freq,
        origin=origin,
        label=label,
        closed=closed
    ).agg(func)
    return _floor(ds, freq)


def _floor_month(ds):
    ds.data.index = ds.data.index - pd.to_timedelta(ds.data.index.day - 1,
                                                    unit='d')
    return ds


def _floor_year(ds):
    ds.data.index = ds.data.index - YEAR_BEGIN_OFFSET
    return ds


_FLOOR_METHODS = {
    (TIME_SERIES, 'M'): _floor_month,
    (TIME_SERIES, 'Y'): _floor_year
}


def _floor(ds, freq):
    """
    A DataSet's index should be only as precise as its frequency. This method
    floors the index values up to the precision of the DataSet.

    For instance, the day does not matter for a Monthly dataset. But Pandas
    requires the year, month, and day to be specified. So for ease
    of joining two DataSets after transformation, we pick the first date we can
    without changing the important date parts. For example, if '2020-01-21' is
    in the index, it will be normalized to `2020-01-01'.
    """
    if (ds.dtype, freq[1]) not in _FLOOR_METHODS:
        return ds
    return _FLOOR_METHODS[(ds.dtype, freq[1])](ds)


def _default_downsample(ds: DataSet, freq: str) -> DataSet:
    """
    Apply default downsample function to DataSet.
    """
    try:
        ds.data = ds.data.astype(FLOAT64)
        return _downsample(ds, freq, DEF_DOWNSAMPLE, origin=DEF_ORIGIN)
    except ValueError:
        return _downsample(ds, freq, DEF_DOWNSAMPLE_FALLBACK,
                           origin=DEF_ORIGIN)


def _upsample(ds: DataSet, freq: str, func: str) -> DataSet:
    """
    Convert a DataSet with lower sampling freq. to higher sampling freq.
    """
    if not func:
        return _upsample(ds, freq, DEF_UPSAMPLE)
    if FFILL == func:
        ds.data = ds.data.to_period(freq=ds.stype)
        ds.data = ds.data.resample(freq).ffill()
        ds.data.index = ds.data.index.to_timestamp()
    return ds


def select(names) -> Callable[[DataSet], DataSet]:
    """
    Returns a function that selects columns from a DataSet.
    """
    def f(ds):
        if not names:
            return ds
        ds.cols = [col for col in ds.cols
                   if col.name in names]
        ds.data = ds.data[names]
        return ds
    return f


def rename(d: dict) -> Callable:
    """
    Returns a function that renames DataSet column names.
    """
    def f(ds):
        ds.data = ds.data.rename(columns=d)
        for col in ds.cols:
            if col.name in d:
                col.name = d[col.name]
        return ds
    return f


def filter_start(ds, start):
    """
    Filter DataSet's rows according to the spec.
    """
    if start:
        ds.data = ds.data[ds.data.index >= start]
    return ds


def strip_nan(ds: DataSet):
    """
    Remove rows with NaN entries from top and bottom.
    """
    ds.data = _remove_nan_from_top(ds.data)
    ds.data = _remove_nan_from_bottom(ds.data)
    return ds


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


FILTER_KINDS = {
    STRIP_NAN: strip_nan
}


def post_filter(ds: DataSet, kind: str):
    """
    Filters out DataSet rows post join.
    """
    if kind not in FILTER_KINDS:
        raise UnknownPostFilterKind(
            f"Unknown filter kind: {kind}. "
            f"Could not filter DataSet (ds={ds.name})."
        )
    return FILTER_KINDS[kind](ds)


def retitle(ds: DataSet,
            title: str):
    """
    Rename the DataSet (if a title is given).
    """
    if title:
        ds.name = title
    return ds


def orient(ds: DataSet, orientation: str):
    """
    Orient the DataSet.
    """
    ds.orientation = orientation
    return ds


def sort(ds: DataSet, srt_order: str):
    """
    Sort a DataSet.
    """
    ds.data = ds.data.sort_index(ascending=(srt_order.lower() == ASC))
    ds.order = srt_order
    return ds
