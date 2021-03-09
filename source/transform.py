# Copyright © 2020 API MixMaster LLC. All rights reserved.
import pandas as pd

from typing import List, Callable

from exceptions.exceptions import UnknownPostFilterKind
from source.constants import STRIP_NAN
from source.data_set import DataSet
from aql.spec import APISpec, ColSpec, Target

FLOAT64 = 'float64'
INT64 = 'int64'
PANDAS_INT64 = 'Int64'
COL_AXIS = 1
DIFF = 'diff'
DEF_ORIGIN = 'start_day'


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
        # TODO: removal doesn't entirely work. Since typing is done by column,
        #   and we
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
             func: str,
             origin: str = None,
             label: str = None,
             closed: str = None) -> DataSet:
    """
    Resample DataSet.
    """
    diff = _freq_diff(ds.stype, freq)

    if diff < 0:
        ds = _downsample2(ds, freq, func, origin, label, closed)
    elif diff > 0:
        ds = _upsample2(ds, freq, func)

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


def transform(ds: DataSet,
              api_spec: APISpec,
              target: Target) -> DataSet:
    """
    Transform a DataSet according to the api spec.

    Parameters
    ----------
    ds : DataSet
    api_spec : APISpec
    target : Target

    Returns
    -------
    DataSet
    """
    _shift_index(api_spec, ds)

    _select_rows(api_spec, ds)

    _transform_cols(api_spec, ds, target.freq, target.origin)

    filter_start(ds, target.start)

    return ds


def _shift_index(api_spec, ds):
    """
    Shifts the DataFrames' index forward or backward while keeping the rows
    in-place.
    """
    if api_spec.index:
        shift = api_spec.index.shift
        shift_index(ds, shift)


def _select_rows(api_spec, ds):
    """
    Select rows meeting a query condition.
    """
    for row_spec in api_spec.row_specs:
        ds = select_rows(ds, row_spec.cond)

    return ds


def _transform_cols(api_spec, ds, freq, origin):
    """
    Selects a DataSet's columns and resamples a DataSet to a new frequency if
    the api_spec so specifies.
    """
    col_specs = api_spec.col_specs
    _prep_cols(col_specs, ds)
    if _change_in_freq(ds, freq):
        _update_freq(col_specs, freq, ds, origin)
    else:
        _update_no_freq(col_specs, ds)

    _format(col_specs, ds)
    _rename(col_specs, ds)


def _format(col_specs, ds):
    """
    Format columns.
    """
    col_format = {k: v for cs in col_specs for k, v in cs.format.items()}

    for col_nm, fmt in col_format.items():
        ds.data[col_nm] = ds.data[col_nm].map(lambda x: f'{x:{fmt}}')


def _rename(col_specs, ds):
    """
    Rename the DataSet's columns.
    """
    return rename({k: v for cs in col_specs for k, v in cs.rename.items()})(ds)


def _change_in_freq(ds, freq):
    return freq is not None and ds.stype != freq


def _prep_cols(col_specs, ds):
    """
    Select and type-cast columns
    """
    type_casters = dict()
    for col_spec in col_specs:
        type_ = col_spec.type_
        col_nms = col_spec.col_nms
        if type_ is None:
            return

        type_casters.update({col_nm: type_ for col_nm in col_nms})

    for col_nm, type_ in type_casters.items():
        if type_ in (FLOAT64, INT64, PANDAS_INT64):
            # remove non-numeric entries in a column
            ds.data = ds.data[pd.to_numeric(
                ds.data[col_nm], errors='coerce'
            ).notnull()]
        ds.data[col_nm] = ds.data[col_nm].astype(FLOAT64)
        ds.data[col_nm] = ds.data[col_nm].astype(type_)


def _update_freq(col_specs, freq, ds, origin):
    """
    Update the DataFrame's frequency.
    """
    diff = _freq_diff(ds.stype, freq)
    if diff < 0:
        _downsample(col_specs, ds, freq, origin)
    elif diff > 0:
        _upsample(col_specs, ds, freq)

    ds.stype = freq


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
    # TODO: consider creating a DataType object that has a __cmp__ method
    # built in

    period_size_1 = _period_size(stype1)
    period_size_2 = _period_size(stype2)

    return period_size_1 - period_size_2


def _period_size(stype: str) -> int:
    # TODO: find a more accurate way of comparing period sizes
    period_size_map = \
        {'S': 1,
         'Min': 60,
         'H': 360,
         'D': 8640,  # D ~ 360*24
         'M': 267840,  # M ~ 360*24*31
         'Y': 3153600}  # Y ~ 360*24*365

    n = int(stype[0])
    key = stype[1]
    return n * period_size_map[key]


def _downsample(col_specs: List[ColSpec],
                ds: DataSet,
                freq: str,
                origin: str):
    """
    Resample a DataSet from a higher frequency to a lower frequency.
    """
    cols = []
    series = []

    for cs in col_specs:
        for col_nm in cs.col_nms:
            if not origin:
                origin = DEF_ORIGIN

            series.append(ds.data[col_nm].resample(
                freq,
                origin=origin,
                label=cs.label,
                closed=cs.closed
            ).agg(cs.func))

        cols.extend([col for col in ds.cols if col.name in cs.col_nms])

    ds.data = pd.concat(series, axis=COL_AXIS)
    ds.cols = cols


def _upsample(col_specs: List[ColSpec], ds: DataSet, freq: str):
    """
    Resample a DataSet from a lower frequency to a higher frequency.
    """
    cols = []
    series = []

    for col_spec in col_specs:
        func = col_spec.func
        for col_nm in col_spec.col_nms:
            if 'ffill' in func:
                series.append(ds.data[col_nm].resample(freq).ffill())
            else:
                raise Exception(f'Upsample method "{func}" not implemented.')

        cols.extend([col for col in ds.cols if col.name in col_spec.col_nms])

    ds.data = pd.concat(series, axis=COL_AXIS)
    ds.cols = cols


def _update_no_freq(col_specs: List[ColSpec],
                    ds: DataSet):
    """
    Select columns for DataSet or modify columns without modifying freq.
    """
    if not col_specs:
        # if no col specs, keep all columns
        return

    col_funcs = dict()
    for cs in col_specs:
        col_funcs.update({nm: _prep_func(cs.func) for nm in cs.col_nms})

    ds = select(col_funcs)(ds)

    # apply
    ds.data = ds.data.apply(_multi_func(col_funcs))


def _downsample2(ds: DataSet,
                 freq: str,
                 func: str,
                 origin: str = None,
                 label: str = None,
                 closed: str = None) -> DataSet:
    """
    Resample a DataSet from a higher frequency to a lower frequency. One
    function is applied across all columns of the DataSet.
    """
    ds.data = ds.data.resample(
        freq,
        origin=origin,
        label=label,
        closed=closed
    ).agg(func)

    return ds


def _upsample2(ds, freq, func) -> DataSet:
    if 'ffill' == func:
        ds.data.resample(freq).ffill()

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


def _multi_func(functions: dict):
    """
    Returns a function that applies a function per column of a DataFrame.

    Parameters
    ----------
    functions : dict
        The key is the column name and the value is the function that will
        apply to the column with that name.
    """
    def f(col):
        return functions.get(col.name)(col)
    return f


def _prep_func(func: str):
    if func == DIFF:
        return _diff
    return func or _id


def _id(x):
    """
    Identity function.
    """
    return x


def _diff(series: pd.Series):
    return series - series.shift(periods=1)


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
