"""
Copyright 2020-2021 API MixMaster LLC. All rights reserved.
This file has the DataSet class and its auxilliaries.
This is our fundamental class for representing the data
we get from an API, as well as the new data sets we
get from combining APIs.
"""
import copy
import json
import time
import functools
import pathlib
import contextlib as ctxt
import unittest.mock as mock
from datetime import datetime
from typing import List, Union, Optional

import pandas as pd
import numpy as np
import typing
import werkzeug.exceptions as wz

import common.log as lg

import datasource.domain as dom
from datasource.col import Col
import datasource.col as col
from datasource.colset import ColSet
import datasource.primary_key as pk
import datasource.stype as styp
import dataset.time_fmts as tfmt
import dataset.constants as dsc
import dataset.discover_key as dkey
from dataset.api import call, URL

from datasource.parse_resp import extract_df, ORIENTATION, DEF_ORIENTATION

from exceptions.exceptions import DTypeMismatchError, STypeMismatchError

# the next two will be filled in later:
_FLOOR_METHODS = None
_L2S_METHODS = None

SIMPLE = 'simple'
METHOD = 'method'

# DataSet fields
POSTAL_CODE = 'postal code'
NAME = 'name'
DESCR = 'descr'
TAG = 'tag'
DTYPE = 'dtype'
STYPE = 'stype'
API_RESP_HDRS = 'api_resp_hdrs'
OUR_HDRS = 'our_hdrs'
COLS = 'cols'
DATA = 'data'
STATS = 'stats'

# API Fields
API_COLS = 'cols'
API_RENAME = 'rename'
COL_DOMAIN = 'col_domain'
DROP = 'drop'

# sort orders
ASC = 'asc'
DESC = 'desc'

ORDER = 'order'
DEF_DF_JSON_ORIENT = 'index'
PANDAS_TABLE_ORIENT_DATA = 'data'
DEF_DS_NAME = 'Data Set'
DEF_DS_DESCR = 'Default Data Set'
DEF_ORDER = ASC
IDX_COL_POSITION = 0

# pandas
PANDAS_IDX_AXIS = 0
PANDAS_COL_AXIS = 1
YEAR_BEGIN_OFFSET = pd.tseries.offsets.YearBegin(1)
DEF_TYPE = col.FLOAT64
FLOAT64 = col.FLOAT64
INT64 = col.INT64
PANDAS_INT64 = col.PANDAS_INT64
VALID_LABELS = ['right', 'left']
VALID_CLOSED = ['right', 'left']
LINEAR = 'linear'
REINDEX_METHOD = 'bfill'
REINDEX_LIMIT = 1

# Sampling functions:
MEAN = 'mean'
LAST = 'last'
FIRST = 'first'
SUM = 'sum'
DEF_ORIGIN = 'start_day'

# constants dealing with keys:
KEY_TYPE = pk.KEY_TYPE
DISCOVER = pk.DISCOVER
BY_COL_NM = pk.BY_COL_NM
MULTI_COL_DATETIME = pk.MULTI_COL_DATETIME
NO_OP = pk.NO_OP
DEF_KEY_TYPE = pk.DEF_KEY_TYPE
PK_FMT = 'pk_fmt'

ADD_COLS = 'add_cols'


def add_cols(api: dict, df: pd.DataFrame):
    """
    Add user-specified columns to the DataFrame.
    """
    for col_nm, label in api.get(ADD_COLS, dict()).items():
        df[col_nm] = label
    return df


def is_ascend(order):
    return order.lower() == ASC


def fmt_date_index(dset, index):
    date_format = tfmt.get_date_fmt(dset.stype)
    return index.strftime(date_format)


def make_pk(metadata: dict, df: pd.DataFrame) -> pd.DataFrame:
    """
    Finds and creates a DataFrame's index from a DataFrame's columns.
    """
    key_type = metadata.get(KEY_TYPE, DEF_KEY_TYPE)
    ms = _KEY_TYPE_METHODS[key_type]
    for m in ms:
        df = m(metadata, df)
    return df


def _by_column_name(metadata: dict, df: pd.DataFrame) -> pd.DataFrame:
    return pk.pk_by_col_nm(col_nm=metadata.get('pk_nm'), df=df)


def _multi_col_datetime(metadata: dict, df: pd.DataFrame) -> pd.DataFrame:
    return multi_col_date(
        metadata=metadata,
        df=df
    )


def _format(metadata: dict, df: pd.DataFrame) -> pd.DataFrame:
    """
    We rename the primary key to a common name to easily
    merge DataFrames later on.
    """
    common_pk_nm = pk.get_common_pk_nm(metadata.get(DTYPE),
                                       metadata.get(STYPE))
    df.index = df.index.rename(common_pk_nm)
    _type_index(metadata.get(DTYPE),
                metadata.get(STYPE),
                df,
                metadata.get(PK_FMT))
    return df


def _type_index(dtype, stype_str, df, pk_fmt):
    """
    Type-casts DataFrame index.
    """
    if dtype == dsc.TIME_SERIES:
        df.index = pd.to_datetime(df.index, format=pk_fmt)
        fmt = tfmt.get_date_fmt(styp.SType(stype_str))
        df.index = df.index.strftime(fmt)
        df.index = pd.to_datetime(df.index)
    return df


def _sort_df_idx(_: dict, df: pd.DataFrame):
    """
    Sorts DataFrame index.
    """
    return df.sort_index()


_KEY_TYPE_METHODS = {
    DISCOVER: [dkey.discover, _format, _sort_df_idx],
    BY_COL_NM: [_by_column_name, _format, _sort_df_idx],
    MULTI_COL_DATETIME: [_multi_col_datetime, _format, _sort_df_idx],
    NO_OP: []
}


PK_TOKENS = 'pk_tokens'
COL = 'col'
FMT = 'fmt'
Y = 'year'
M = 'month'
D = 'day'

FMT_DATE_PART = {
    '%Y': Y,
    '%y': Y,
    '%m': M,
    '%B': M,
    '%b': M,
    '%d': D,
    '%j': D
}

ISO_DATE_FMT = '%Y-%m-%d'


def multi_col_date(metadata: dict, df: pd.DataFrame) -> pd.DataFrame:
    """
    Sets DataFrame index for Time Series DataSets where the index is spread
    over multiple columns.
    """
    pk_toks = metadata.get(PK_TOKENS)
    dt = pd.to_datetime(
        _dt_str(df, pk_toks),
        format=ISO_DATE_FMT
    )
    df = df.set_index(dt)
    return _drop_date_cols(pk_toks, df)


def _drop_date_cols(pk_toks: dict, df: pd.DataFrame) -> pd.DataFrame:
    """
    Drops columns that were used to build the primary key.
    """
    return df.drop([token[COL] for token in pk_toks], axis=PANDAS_COL_AXIS)


def _dt_str(df: pd.DataFrame, pk_toks: dict) -> str:
    """
    Extract a string column that will serve as the DataFrame's index.

    The tokens tell us where to find the date parts in the DataFrame.
    We return the column in the ISO standard format for datetimes.
    """
    date_parts = {}
    for pk_tok in pk_toks:
        for dp in _dps(pk_tok):
            date_parts[dp] = _extract_date_part(
                df, pk_tok[COL], pk_tok[FMT], dp
            )
    _set_defaults(date_parts)
    return date_parts[Y] + '-' + date_parts[M] + '-' + date_parts[D]


def _dps(pk_tok) -> list:
    """
    Return list of date parts in this pk token.
    """
    return [FMT_DATE_PART[fmt] for fmt in FMT_DATE_PART if fmt in pk_tok[FMT]]


def _extract_date_part(df: pd.DataFrame,
                       col_nm: str,
                       fmt: str,
                       date_part: str):
    """
    Extract date part from DataFrame.
    """
    return df[col_nm].apply(
        lambda x: STRP[date_part](x, fmt)
    )


def _strpyear(x: str, fmt: str):
    """
    Get year from string.
    """
    return str(time.strptime(str(x), fmt).tm_year).zfill(4)


def _strpmonth(x: str, fmt: str):
    """
    Get month from string.
    """
    return str(time.strptime(str(x), fmt).tm_mon).zfill(2)


def _strpday(x: str, fmt: str):
    """
    Get day from string.
    """
    return str(time.strptime(str(x), fmt).tm_mday).zfill(2)


STRP = {
    Y: _strpyear,
    M: _strpmonth,
    D: _strpday
}


def _set_defaults(date_parts: dict):
    """
    If a date part wasn't specified, use current datetime to set default.

    # todo: consider if using "now" for months, days, etc is appropriate
    """
    if Y not in date_parts:
        date_parts[Y] = str(datetime.today().year)


class DataSeries(object):
    """
    Our wrapper around a pandas (for now) Series.
    This is partially implemented and not much used yet.
    """
    def __init__(self, series: pd.Series):
        self.series = series
        self._FLOOR_METHODS = {
            (dsc.TIME_SERIES, 'M'): self._floor_month,
            (dsc.TIME_SERIES, 'Y'): self._floor_year
        }

    def __contains__(self, val):
        """
        Checks that a value is in the DataSeries' index.

        *** IN DEVELOPMENT ***
        """
        return False

    def restrict(self, beg=None, end=None):
        """
        Restricts the domain of a DataSeries to be limited by the given bounds.
        """
        if beg:
            self.series = self.series[beg <= self.series.index]
        if end:
            self.series = self.series[self.series.index <= end]

    def interpolate(self, stype_str, dtype, old_stype, method=LINEAR):
        """
        Transforms a series to the given frequency by applying the given
        interpolation method. For transforming from l2s.
        """
        diff = 0
        if len(self.series) >= 2:
            diff = self.series.iloc[1] - self.series.iloc[0]
        self._reindex(stype_str, dtype, old_stype)
        self.floor(dtype, styp.SType(stype_str))
        self.series.iloc[0] = diff
        self.series.interpolate(method, inplace=True)

    def _reindex(self, stype_str: str, dtype: str, old_stype: styp.SType):
        """
        Reindexes a *series* to the new freq.
        """
        end = self.series.index[-1].to_pydatetime()
        start = tfmt.beg_period(old_stype.get_unit(), old_stype.get_freq(),
                                self.series.index[0].to_pydatetime())
        new_index = pd.date_range(start, end, freq=stype_str)
        new_index.name = pk.get_common_pk_nm(dtype, old_stype)
        self.series = self.series.reindex(
            new_index,
            method=REINDEX_METHOD,
            limit=REINDEX_LIMIT
        )

    def is_unique(self):
        return self.series.is_unique

    def floor(self, dtype, stype: styp.SType):
        """
        This changes a DataSeries's start date to the beginning
        of the new period. This might cause problems!

        For instance, the day does not matter for a Monthly dataset.
        But Pandas requires the year, month, and day to be specified.
        So for ease of joining two DataSets after transformation,
        we pick the first date we can without changing the important
        date parts. For example, if '2020-01-21' is in the index,
        it will be normalized to `2020-01-01'.

        # TODO: add tests
        """
        unit = stype.get_unit()
        if (dtype, unit) in self._FLOOR_METHODS:
            func = self._FLOOR_METHODS[(dtype, unit)]
            func()

    def _floor_month(self):
        """
        Adjust index dates back to the first of the month.
        """
        self.series.index = (self.series.index
                             - pd.to_timedelta(self.series.index.day - 1,
                                               unit='d'))

    def _floor_year(self):
        """
        Adjust index dates back to the first of the year.
        """
        self.series.index = self.series.index - YEAR_BEGIN_OFFSET


def fix_col_types(cols, df):
    """
    Coerces pandas col types into our preferred types.
    Modifies DataFrame in place, so no need for a return.
    """
    for colmn in cols:
        coltype = colmn.get_type()
        if coltype and coltype != col.UNKNOWN:
            col_name = colmn.get_name()
            if coltype == PANDAS_INT64:
                df[col_name] = df[col_name].astype(FLOAT64)
            df[col_name] = df[col_name].astype(coltype)


class DataSet(object):
    """This class represents a distinct collection of data.

    API responses, user-uploaded data, or merges of two DataSets all
    are parsed and stored as a DataSet.

    Attributes
    ----------
    name: str
        The name of the DataSet.
    descr: str
        A description of the DataSet.
    tag: str
        An identifying tag used to refer to a DataSet in an AQL statement
    cols: List[Col]
        A list of the DataSet's columns and metadata about the columns.
        The column's name is unique per DataSet.
    data: pandas.DataFrame
        A Pandas Dataframe
    dtype: str
        The datatype. Examples - "time series", "geographic", "age".
    stype: stype.SType
        The sub-type. Use stype.get_valid_stypes() to see what you can
        construct this with.
    our_hdrs: dict
        The API request headers (if the DataSet was made from an API response).
    api_resp_hdrs: dict
        The API response headers (if the DataSet was made from an API
        response).
    order: str
        The intended sort order.
    """
    @classmethod
    def from_json(cls, ds_json: str):
        """
        Constructs a DataSet from a JSON string.

        Parameters
        ----------
        ds_json : str
            A JSON string.

        Returns
        -------
        DataSet
        """
        ds_json = json.loads(ds_json)
        dtype = ds_json[DTYPE]
        stype = styp.SType(ds_json[STYPE])
        df_json_str = json.dumps(ds_json[DATA])
        df = pd.read_json(df_json_str, orient=DEF_DF_JSON_ORIENT)
        df.index = df.index.astype('string')
        if dtype == dsc.TIME_SERIES:
            df.index = pd.to_datetime(df.index)
        # TODO: If the index doesn't get a name from the json
        # find and use the common primary key name for it
        # Query: how will getting this help us?
        cols = [Col.from_json(col_json) for col_json in ds_json[COLS]]
        fix_col_types(cols, df)
        return cls(ds_json[NAME], ds_json[DESCR], dtype=dtype,
                   stype=stype, cols=cols, df=df,
                   orientation=ds_json.get(ORIENTATION),
                   order=ds_json.get(ORDER))

    def __init__(self,  # noqa CFQ002
                 name: str,
                 descr: str,
                 tag: str = None,
                 dtype: str = None,
                 stype=None,
                 our_hdrs: dict = None,
                 api_resp_hdrs: dict = None,
                 cols=None,
                 df: Optional[pd.DataFrame] = None,
                 orientation: str = None,
                 order: str = None):
        self.name = name
        self.descr = descr
        self.tag = tag
        # This isinstance should go away soon!
        if cols is None or isinstance(cols, list):
            lg.log_debug('Setting cols by initing a ColSet.')
            self.cols = ColSet(cols)
        elif isinstance(cols, ColSet):
            self.cols = cols
        else:
            raise(TypeError(f'Bad type for DataSet cols: {type(cols)=}'))
        self.dtype = dtype
        # This ridiculous bit of stype instancing should go away soon!
        if stype is None:
            self.stype = None
        elif isinstance(stype, str):
            self.stype = styp.SType(stype)
        elif isinstance(stype, styp.SType):
            self.stype = stype
        else:
            raise ValueError(f'Invalid stype: {type(stype)}')
        self.our_hdrs = our_hdrs
        self.api_resp_hdrs = api_resp_hdrs
        self.orientation = orientation or DEF_ORIENTATION
        self.order = order or DEF_ORDER
        if df is None:
            self.data = None  # Maybe later: pd.DataFrame()
        else:
            self.data = df.sort_index(ascending=(is_ascend(self.order)))
        self.stats = None

    def __contains__(self, col_nm):
        """
        Does this DataSet contain a column named col_nm?
        """
        return self.cols.get_col_by_nm(col_nm) is not None

    def __len__(self):
        """
        Returns the number of rows in the data.
        """
        if self.data is None:
            return 0
        else:
            return len(self.data.index)

    def __str__(self):
        return "\n".join([
            f'name = {self.name}',
            f'descr = {self.descr}',
            f'tag = {self.tag}',
            f'cols = {self.cols}',
            f'data = {self.data}',
            f'stats = {self.stats}',
            f'orientation = {self.orientation}',
            f'dtype = {self.dtype}',
            f'stype = {self.stype}',
            f'our_hdrs = {self.our_hdrs}',
            f'api_resp_hdrs = {self.api_resp_hdrs}',
            f'order = {self.order}'
        ])

    def __repr__(self):
        return f"<DataSet {json.dumps(self.to_json(), indent=4)}>"

    def __eq__(self, other):
        """
        True if all fields are equal between the two DataSets.
        The header fields are not considered.
        """
        ret = True
        ret = ret and self.name == other.name
        ret = ret and set(self.cols) == set(other.cols)
        ret = ret and self.data.equals(other.data)
        ret = ret and self.dtype == other.dtype
        ret = ret and self.stype == other.stype
        ret = ret and self.orientation == other.orientation
        ret = ret and self.order == other.order
        return ret

    def set_index(self, new_index: str):
        return self.data.set_index(new_index)

    def is_time_series(self):
        return self.dtype == dsc.TIME_SERIES

    def get_col_by_nm(self, nm: str):
        """
        Gets a column by name.
        """
        return self.cols.get_col_by_nm(nm)

    def get_index(self):
        return self.data.index

    def to_json(self, sort=False) -> dict:
        """
        Returns
        -------
        dict
            The DataSet as a jsonifiable dict.
        """
        stype_json = None
        if self.stype is not None:
            stype_json = self.stype.to_json()
        cols = self.cols.to_json(sort, self.stype)
        data = self._data_to_json(sort=sort, cols=cols)
        return {
            NAME: self.name,
            DESCR: self.descr,
            TAG: self.tag,
            DTYPE: self.dtype,
            STYPE: stype_json,
            OUR_HDRS: self.our_hdrs,
            API_RESP_HDRS: self.api_resp_hdrs,
            COLS: cols,
            DATA: data,
            STATS: self.stats,
            ORIENTATION: self.orientation,
            ORDER: self.order
        }

    def _data_to_json(self, sort=False, orient=DEF_DF_JSON_ORIENT, cols=None):
        if self.data is None:
            return None
        if not sort:
            df = self.data.copy(deep=True)
            if self.is_time_series():
                date_format = tfmt.get_date_fmt(self.stype)
                df.index = df.index.strftime(date_format)
            json_str = df.to_json(orient=orient)
            return json.loads(json_str)
        else:
            return [self._sorted_row(index, row, cols)
                    for index, row in self.iterrows()]

    def _sorted_row(self, index, row, cols_json):
        return self._sorted_row_index(index) \
               + self._sorted_row_values(row, cols_json)

    def _sorted_row_index(self, index) -> List:
        index_str = tfmt.fmt_dt(
            index.to_pydatetime(),
            tfmt.get_date_fmt(self.stype)
        )
        return [index_str]

    def _sorted_row_values(self, row, cols_json) -> List:
        return [self._fmt_pd_val_for_json(row[colmn[NAME]])
                for colmn in cols_json[IDX_COL_POSITION + 1:]]

    def _fmt_pd_val_for_json(self, val):
        if isinstance(val, np.int64):
            ret = int(val)
        elif isinstance(val, np.float64):
            if np.isnan(val):
                ret = None
            else:
                ret = float(val)
        else:
            ret = str(val)
        return ret

    def prep_for_delivery(self, order=ASC):
        """
        The intention here is to have a method that does any last
        moment preparation before the DataSet is "sent off" to a
        client. Right now, that means getting the stats and getting
        the sort order correct.
        """
        self.sort(order)
        self.calc_stats()

    def calc_stats(self):
        """
        Calculate some common stats for the DataSet. Use
        pandas default set for now. They get returned as a DataFrame;
        we'll turn them into a tab-delimited string.
        """
        stats_df = self.data.describe()
        self.stats = stats_df.to_csv(sep='\t', index=1)

    def get_last_date(self):
        return tfmt.np_dt_to_str(self.data.index.values[-1])

    def _fmt_pd_entry_for_json(self, entry):
        if isinstance(entry, np.int64):
            ret = int(entry)
        elif isinstance(entry, np.float64):
            if np.isnan(entry):
                ret = None
            ret = float(entry)
        else:
            ret = str(entry)
        return ret

    def to_csv(self) -> str:
        """
        Returns
        -------
        str
            Returns our DataSet's data as a csv-formatted string.
        """
        if self.is_time_series():
            date_format = tfmt.get_date_fmt(self.stype)
            self.data.index = self.data.index.strftime(date_format)
        return self.data.to_csv()

    def iterrows(self):
        return self.data.iterrows()

    def get_name(self) -> str:
        """
        Return's the DataSet's name.
        """
        return self.name

    def set_title(self, new_title):
        """
        TODO: rename method to "set_name"
        """
        self.name = new_title
        return self

    def select_rows(self, cond):
        """
        Alters this DataSet to contain only data rows meeting cond.
        """
        self.data.query(cond, inplace=True)

    def select_col(self, name):
        """
        This reduces a data_set to one? column.
        Should be renamed.
        """
        self.cols = ColSet([colmn for colmn in self.cols if colmn.get_name() ==
                            name])
        self.data = self.data[[name]]

    def rename_col(self, old_nm, new_nm):
        colmn = self.get_col_by_nm(old_nm)
        if colmn is None:
            raise IndexError(f'In rename_col {old_nm} not found.')
        colmn.set_name(new_nm)
        self.data = self.data.rename(columns={old_nm: new_nm})

    def shift_index(self, period: str):
        """
        Updates the index values by the given period.

        For example, given the dataset
        2020-01-03   1
        2020-01-10   2
        2020-01-17   3

        and given the period of '-2D',

        the result index will be
        2020-01-01   1
        2020-01-08   2
        2020-01-15   3
        """
        self.data.index = self.data.index + pd.Timedelta(period)

    def shift_align_origin(self, origin):
        """
        Shifts a DataSet's index to align with the given origin.

        For example, we're given a weekly DataSet occurring on Tuesdays. If
        "origin" is a date on a "Wednesday", we add one day to each index
        value.

        *** NOT PRODUCTION READY ***
        *** Currently works only for weekly datasets. ***
        """
        if tfmt.is_weekly(
                self.stype.get_unit(),
                self.stype.get_freq()
        ):
            dist = f'{tfmt.dow_diff(self.get_last_date(), origin)}D'
            self.shift_index(dist)

    def copy(self):
        return DataSet(
            name=self.name,
            descr=self.descr,
            tag=self.tag,
            dtype=self.dtype,
            stype=self.stype,
            our_hdrs=self.our_hdrs,
            api_resp_hdrs=self.api_resp_hdrs,
            cols=self.cols.copy(),
            df=self.data.copy()
        )

    def filter_start(self, start):
        """
        Filter DataSet's rows where index >= start.
        We must return self to use this as a filter!
        """
        assert start is not None
        self.data = self.data[self.data.index >= start]
        return self

    def strip_nan(self):
        """
        Remove rows with NaN entries from top and bottom.
        Rows with NaNs "in the middle" will remain.
        We must return self to use this as a filter!
        """
        self._remove_nan_from_top()
        self._remove_nan_from_bottom()
        return self

    def _remove_nan_from_top(self):
        """
        Support for strip_nan().
        Remove rows with NaN from the top of the DataFrame until a row
        is reached without a NaN entry.
        """
        for index, row in self.data.iterrows():
            if row.isnull().values.any():
                self.data.drop(index, inplace=True)
                continue

    def _remove_nan_from_bottom(self):
        """
        Support for strip_nan().
        Remove rows with NaN from the bottom of the DataFrame until a row
        without a NaN entry is reached.
        Q: Are these two reversals expensive?
        """
        self.data = self.data[::-1]
        self._remove_nan_from_top()
        self.data = self.data[::-1]

    def orient(self, orientation: str):
        """
        Orient the DataSet.
        """
        self.orientation = orientation

    def sort(self, order: str):
        """
        Sort this DataSet.
        """
        self.data.sort_index(ascending=is_ascend(order),
                             inplace=True)
        self.order = order

    def is_sorted(self, order=ASC):
        """
        Returns True if `self` is sorted in `order`.
        False otherwise.
        """
        df = self.data
        return df.equals(df.sort_index(ascending=is_ascend(order)))

    def retype_cols(self, new_type):
        """
        When we get the cols in from an API call, they may not have
        the correct type. Thus this method.
        """
        self.cols.retype_cols(new_type)
        if col.is_numeric_type(new_type):
            self._cast_cols_to_numeric()
            # There is a Pandas bug with converting strings to Int64.
            # Thus we first have to make the col FLOAT64...
            self.data = self.data.astype(FLOAT64)
        # and NOW we make it the type we really want:
        self.data = self.data.astype(new_type)
        # TODO: seek less kludgy work-around;
        # check if pandas fixed this

    def _cast_cols_to_numeric(self):
        """
        Casts columns to numeric. Non-numeric entries are changed to NaN.
        """
        # Q: should this removal be an AQL option?
        # Q: should this removal be added to Column footnotes?
        for col_nm in self.data:
            self.data[col_nm] = pd.to_numeric(
                self.data[col_nm], errors='coerce'
            )

    def format_cols(self, fmt):
        for col_nm in self.data:
            self.data[col_nm] = self.data[col_nm].map(lambda x: f'{x:{fmt}}')
            # why do we make the new type OBJECT?
            self.get_col_by_nm(col_nm).set_type(col.OBJECT)

    def longer_time_to_shorter(
            self,
            stype_str: str,
            func: str = None,
            origin: str = None
    ):
        """
        Breakout data to fit a shorter time frame.
        """
        self.data = pd.concat([
            self._l2s_col(
                col_nm,
                self.dtype,
                func,
                stype_str,
                origin
            )
            for col_nm in self.data
        ], axis=PANDAS_COL_AXIS)
        self.stype = styp.SType(stype_str)

    def _l2s_col(self,
                 col_nm: str,
                 dtype: str,
                 func: str,
                 stype_str: str,
                 origin: str) -> pd.Series:
        """
        Convert column from a longer to a shorter period column.

        Parameters
        ----------
        col_nm: str
            the name of the column we are converting
        dtype: str
            the DataSet's dtype
        func: str
            the name of the func we wish to use to resample (if none is given
            we try to apply an appropriate default.)
        stype_str: str
            the desired frequency
        """
        col = self.get_col_by_nm(col_nm)
        # out of caution, make a deep copy of the series
        # todo: determine if this is really necessary
        series = copy.deepcopy(self.data[col_nm])
        # todo: use the func arg if given one
        func = _L2S_METHODS[col.get_domain()]
        return func(series, dtype, stype_str, self.stype, origin)

    def _prepare_origin(self, origin: str):
        """
        In order to resample, the origin should be a datetime.

        Sometimes the client may pass a non-datetime origin, such as "Tuesday".
        Here we translate those kinds of inputs to datetimes.
        """
        freq = self.stype.get_freq()
        if tfmt.is_weekly(self.stype.get_unit(), freq) \
                and origin.lower() in tfmt.DOW_TO_ISO_CODE:
            fmt = tfmt.get_date_fmt(self.stype)
            first_date = self.data.index[0].strftime(fmt)
            origin = tfmt.day_of_week_origin(weekday=origin,
                                             ref_date=first_date)
        return origin

    def shorter_time_to_longer(self,
                               styp_str: str,
                               func: str = None,
                               origin: str = DEF_ORIGIN,
                               label: str = None,
                               closed: str = None):
        """
        Combine data to fit a longer time frame.
        """
        if label is not None:
            assert label in VALID_LABELS
        if closed is not None:
            assert closed in VALID_CLOSED

        self.stype = styp.SType(styp_str)
        origin = self._prepare_origin(origin)
        self.data = pd.concat([
            _s2l_col(
                self.get_col_by_nm(col_nm),
                self.data[col_nm],
                styp_str,
                func,
                origin,
                label,
                closed
            )
            for col_nm in self.data
        ], axis=PANDAS_COL_AXIS)
        self._floor()

    def set_period(self, stype):
        if isinstance(stype, str):
            self.stype = styp.SType(stype)
        elif isinstance(stype, styp.SType):
            self.stype = stype
        else:
            raise ValueError(f'Invalid stype: {type(stype)}')

    def get_time_unit(self):
        return self.stype.get_unit()

    def get_time_freq(self):
        return self.stype.get_freq()

    def _floor_month(self):
        """
        Adjust index dates back to the first of the month.
        """
        self.data.index = (self.data.index
                           - pd.to_timedelta(self.data.index.day - 1,
                                             unit='d'))

    def _floor_year(self):
        """
        Adjust index dates back to the first of the year.
        """
        self.data.index = self.data.index - YEAR_BEGIN_OFFSET

    def _floor_quarter(self):
        """
        Adjust index dates back to first day of each quarter.
        """
        self.data.index = self.data.index.to_period(f'1{tfmt.QUARTER}')
        self.data.index = self.data.index.to_timestamp()

    def _floor(self):
        """
        This changes a dataset's start date to the beginning
        of the new period. This might cause problems!

        For instance, the day does not matter for a Monthly dataset.
        But Pandas requires the year, month, and day to be specified.
        So for ease of joining two DataSets after transformation,
        we pick the first date we can without changing the important
        date parts. For example, if '2020-01-21' is in the index,
        it will be normalized to `2020-01-01'.
        """
        if (self.dtype, self.get_time_unit()) in _FLOOR_METHODS:
            func = _FLOOR_METHODS[(self.dtype, self.get_time_unit())]
            func(self)


def from_api_call(api_id: Union[str, int]) -> Optional[DataSet]:
    """
    Call an API and return a DataSet from the response.
    The call to the API should NOT be in here!
    Parameters
    ----------
    api_id
        The id of the api to be called.

    Returns
    -------
    DataSet
        Constructed from the API's configuration and API call's response.
    """
    api, resp = call(api_id)
    df = extract_df(api_id, api, resp)
    if df is None:
        return None
    if api.get(API_COLS):
        _drop_cols(api, df)
        df = make_pk(api, df)
        cols = _cols_from_api_call(api, df)
        _gen_new_col_nms(api, df, cols)
    else:
        df = _drop_cols_deprecated(api, df)
        df = add_cols(api, df)
        df = _gen_new_col_nms_deprecated(api, df)
        df = make_pk(api, df)
        cols = _cols_from_api_call_deprecated(api, df)
    return DataSet(
        api.get(NAME),
        api.get(DESCR),
        tag=str(api_id),
        dtype=api.get(DTYPE),
        stype=api.get(STYPE),
        our_hdrs=api.get('headers'),
        # the response headers have type "CaseInsensitiveDict"
        # defined in the requests library. For ease of use,
        # we translate that to a normal python dict here. Keys
        # are lower-cased.
        api_resp_hdrs=dict(resp.headers.lower_items()),
        cols=cols,
        df=df,
        orientation=api.get(ORIENTATION)
    )


def _cols_from_api_call(
        api: dict,
        df: pd.DataFrame) -> typing.List[Col]:
    col_nms = list(df) if df is not None else []
    footnotes = {
        col.SOURCE: api.get(col.SOURCE) or api.get(DESCR),
        col.LINK: api.get(col.LINK) or api.get(URL),
        col.DATA_DESCR: api.get(col.DATA_DESCR, col.DEF_DATA_DESCR)
    }
    cols = [
        Col(
            name=col_nm,
            domain=_get_domain(col_nm, api.get(API_COLS, {})),
            footnotes=footnotes
        )
        for col_nm in col_nms
    ]
    return cols


def _get_domain(col_nm: str, api_cols: dict):
    if col_nm in api_cols and col.DOMAIN in api_cols[col_nm]:
        return api_cols[col_nm][col.DOMAIN]
    return None


def _cols_from_api_call_deprecated(api: dict,
                                   df: pd.DataFrame) -> typing.List[Col]:
    col_nms = list(df) if df is not None else None
    footnotes = {col.SOURCE: api.get(col.SOURCE) or api.get(DESCR),
                 col.LINK: api.get(col.LINK) or api.get(URL),
                 col.DATA_DESCR: api.get(col.DATA_DESCR, col.DEF_DATA_DESCR)}
    return [
        Col(
            name=col_nm,
            footnotes=footnotes
        )
        for col_nm in col_nms
    ]


def _linear(series: pd.Series,
            dtype: str,
            stype_str: str,
            old_stype: str,
            origin: str) -> pd.Series:
    # todo: use origin parameter
    dsers = DataSeries(series=series)
    dsers.interpolate(stype_str=stype_str, dtype=dtype, old_stype=old_stype)
    return dsers.series


def _bck_fill(series: pd.Series,
              dtype: str,
              freq: str,
              stype: str) -> pd.Series:
    """
    *** IN DEVELOPENT: NOT READY FOR PRODUCTION ***
    """
    # convert date index to period index in pandas:
    series = series.to_period(freq=stype)
    # because we need a period index to do this:
    series = series.resample(freq).bfill()
    # convert period index back to date index in pandas:
    series.index = series.index.to_timestamp()
    return series


def _l2s_div_beg(dsers: DataSeries, styp_str: str,
                 old_stype: styp.SType) -> pd.Series:
    new_stype = styp.SType(styp_str)
    pcf = tfmt.period_conv_factor(
        old_unit=old_stype.get_unit(),
        old_freq=old_stype.get_freq(),
        new_unit=new_stype.get_unit(),
        new_freq=new_stype.get_freq()
    )
    beg = tfmt.beg_period(old_stype.get_unit(), old_stype.get_freq())
    return dsers.series[dsers.series.index < str(beg)] * pcf


def _l2s_div_current(dsers: DataSeries, freq: str, stype) -> pd.Series:
    """
    ** DEVELOPMENT IN PROGRESS **

    If we are part-way through a period, evenly divide into shorter
    component periods up to "now."

    So for example, suppose "now" is August 9th, 2021, and we're
    transforming a 1Y time series to a 1M. We should not divide year's
    value into 12 equal portions. Rather, we should divide them into seven
    equal parts ending in July.
    """
    old_unit = stype.get_unit()
    old_freq = stype.get_freq()
    # this relying on specific indices must disappear soon!
    new_unit = freq[styp.UNIT_LOC]
    new_freq = int(freq[styp.FREQ_LOC])
    pcf = tfmt.period_conv_factor(
        old_unit=old_unit,
        old_freq=old_freq,
        new_unit=new_unit,
        new_freq=new_freq
    ) / tfmt.pcnt_through_period(
        unit=old_unit,
        freq=old_freq,
    )
    beg = tfmt.beg_period(old_unit, old_freq)
    dsers.series = dsers.series[dsers.series.index < str(tfmt.now())]
    return dsers.series[dsers.series.index >= str(beg)] * pcf


def _fwd_fill(series: pd.Series,
              dtype: str,
              freq: str,
              stype,
              origin: str) -> pd.Series:
    # convert date index to period index:
    series = series.to_period(freq=str(stype))
    # because we need a period index to do this:
    series = series.resample(freq, origin=origin).ffill()
    # convert period index back to date index in pandas:
    series.index = series.index.to_timestamp()
    return series


def _l2s_div(series: pd.Series,
             dtype: str,
             freq: str,
             stype,
             origin: str) -> pd.Series:
    """
    Evenly divides the longer period's values into the smaller period's.
    """
    series = _fwd_fill(
        series,
        dtype,
        freq,
        stype,
        origin
    )
    dsers = DataSeries(series)
    return pd.concat(
        [_l2s_div_beg(dsers, freq, stype),
         _l2s_div_current(dsers, freq, stype)],
        axis=PANDAS_IDX_AXIS
    )


AGG_PCNT_CHANGE_INITIAL = 1


def _agg_pcnt_change(series: pd.Series):
    """
    Aggregates the net percent change over a time series.
    """
    return functools.reduce(
        lambda x, y: x + x*y,
        series,
        AGG_PCNT_CHANGE_INITIAL
    )


# maps domain types to the default method used to transform
# a dataset from a shorter time to a longer one.
DOMAIN_TO_S2L_METHOD = {
    dom.TOTAL: SUM,
    dom.CUMULATIVE: LAST,
    dom.PCNT_CHANGE: _agg_pcnt_change,
    dom.DEFAULT: MEAN,
    None: MEAN,
}


def _s2l_col(colmn: Col,  # noqa CFQ002
             series: pd.Series,
             freq: str,
             func: str = None,
             origin: str = DEF_ORIGIN,
             label: str = None,
             closed: str = None):
    """
    Convert column from a shorter to a longer period column.
    """
    if not func:
        func = DOMAIN_TO_S2L_METHOD[colmn.get_domain()]
    try:
        series = series.astype(FLOAT64)
        colmn.set_type(FLOAT64)
    except ValueError:
        series = series.resample(freq,
                                 origin=DEF_ORIGIN).agg(FIRST)
    else:
        series = series.resample(
            freq,
            origin=origin,
            label=label,
            closed=closed
        ).agg(func)
    return series


DROP_COLS = 'drop_cols'
RENAME_COLS = 'rename_cols'


def _drop_cols(api: dict, df: pd.DataFrame):
    """
    Remove specified columns from the DataFrame.
    """
    api_cols = api.get(API_COLS, {})
    cols_to_drop = [
        col_nm for col_nm in api_cols
        if api_cols[col_nm].get(DROP)
    ]
    cols_to_drop = set(cols_to_drop).intersection(set(df.columns))
    if cols_to_drop:
        df.drop(
            labels=list(cols_to_drop),
            axis=PANDAS_COL_AXIS,
            inplace=True
        )


def _drop_cols_deprecated(api: dict, df: pd.DataFrame) -> pd.DataFrame:
    """
    Remove specified columns from the DataFrame.
    """
    col_nms = set(api.get(DROP_COLS, [])).intersection(set(df.columns))
    return df.drop(
        labels=list(col_nms),
        axis=PANDAS_COL_AXIS
    )


def _gen_new_col_nms(
        api: dict,
        df: pd.DataFrame,
        cols: typing.List[Col]
):
    """
    Rename a Dataframe's columns and a DataSet's columns.
    """
    api_cols = api.get(API_COLS)
    for colmn in cols:
        col_nm = colmn.get_name()
        if (col_nm in api_cols and API_RENAME in api_cols[col_nm]):
            new_name = api_cols[col_nm][API_RENAME]
            df.rename(
                columns={col_nm: new_name},
                inplace=True
            )
            colmn.set_name(new_name)


def _gen_new_col_nms_deprecated(
        api: dict,
        df: pd.DataFrame) -> pd.DataFrame:
    """
    Rename DataFrame columns.
    """
    return df.rename(columns=api.get(RENAME_COLS, {}))


def entry_is_null(entry):
    return pd.isnull(entry)


# to make it east for other modules to create a DataSet for
# testing, we are going to build some scaffolding here:
TEST_COL_NM = 'a'
TEST_COL2_NM = 'b'
TEST_RESP_JSON = {
    "observations": [
        {"date": "2020-01-01",
         TEST_COL_NM: 1,
         TEST_COL2_NM: 3,
         },
        {"date": "2020-02-01",
         TEST_COL_NM: 2,
         TEST_COL2_NM: 4,
         }
    ]
}

TEST_SERIES = pd.Series(
    name=TEST_COL_NM,
    data=[1, 2, 3],
    index=pd.date_range(
        '2020-01-01',
        periods=3,
        freq='1MS',
        name=dsc.DATE
    )
)

TEST_DSERS = DataSeries(TEST_SERIES)

# todo: these datasets have an end-of-month frequency
#   we typically work with beginning-of-month frequencies.
#   It's probably worth changing these test datasets so they fall
#   on the first days of their periods.
TEST_DF1 = pd.DataFrame(columns=[TEST_COL_NM],
                        data=[1, 2],
                        index=pd.date_range('2020-01-01',
                                            periods=2, freq=styp.MONTHLY,
                                            name=dsc.DATE))
TEST_DF_NAN = pd.DataFrame(
    columns=[TEST_COL_NM],
    data=[np.NaN, np.NaN],
    index=pd.date_range('2020-01-01',
                        periods=2, freq=styp.MONTHLY,
                        name=dsc.DATE)
)
TEST_DF2 = pd.DataFrame(columns=[TEST_COL_NM],
                        data=[3, 2],
                        index=pd.date_range('2020-01-01',
                                            periods=2, freq=styp.MONTHLY,
                                            name=dsc.DATE))
TEST_DF3 = pd.DataFrame(columns=[TEST_COL_NM],
                        data=[24, 20, 16, 8, 4, 0],
                        index=pd.date_range('2020-01-01',
                                            periods=6, freq=styp.MONTHLY,
                                            name=dsc.DATE))
TEST_DF4 = pd.DataFrame(columns=[TEST_COL_NM],
                        data=[1] * 24,
                        index=pd.date_range('2020-01-01',
                                            periods=24, freq=styp.DAILY,
                                            name=dsc.DATE))
TEST_DF_PCNT_CHANGE = pd.DataFrame(
    columns=[TEST_COL_NM],
    data=[0.1, 0.5, -0.7, 0.0, 1.1, -0.2],
    index=pd.date_range('2020-01-01',
                        periods=6, freq=styp.MONTHLY, name=dsc.DATE))
TEST_DF1M = pd.DataFrame(columns=[TEST_COL_NM],
                         data=[24],
                         index=pd.date_range('2020-02-15',
                                             periods=1, freq=styp.MONTHLY,
                                             name=dsc.DATE))
TEST_DF1Q = pd.DataFrame(columns=[TEST_COL_NM],
                         data=[3],
                         index=pd.date_range('2020-02-15',
                                             periods=1, freq=styp.QUARTERLY,
                                             name=dsc.DATE))
TEST_DF1Y = pd.DataFrame(columns=[TEST_COL_NM],
                         data=[24],
                         index=pd.date_range('2020-03-15',
                                             periods=1, freq=styp.ANNUALLY,
                                             name=dsc.DATE))
TEST_DF2Y = pd.DataFrame(columns=[TEST_COL_NM],
                         data=[24, 36],
                         index=pd.date_range('2020-03-15',
                                             periods=2, freq=styp.ANNUALLY,
                                             name=dsc.DATE))
TEST_DF_CURRENT_YR = pd.DataFrame(
    columns=[TEST_COL_NM],
    data=[24],
    index=pd.date_range(f'{tfmt.now().year}-03-15',
                        periods=1, freq=styp.ANNUALLY, name=dsc.DATE))
TEST_DF_1W_TUES = pd.DataFrame(columns=[TEST_COL_NM],
                               data=[1] * 4,
                               index=pd.date_range('2020-01-07',
                                                   periods=4, freq=styp.WEEKLY,
                                                   name=dsc.DATE))
TEST_DF_1W_FRI = pd.DataFrame(columns=[TEST_COL_NM],
                              data=[1] * 4,
                              index=pd.date_range('2020-01-10',
                                                  periods=4, freq=styp.WEEKLY,
                                                  name=dsc.DATE))
# TODO: Init this dataframe like the others. And use TEST_COL_NM for the
# data column's name.
TEST_DF_24DAYS = pd.DataFrame(
    data={
        TEST_COL_NM: [
            '1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11',
            '12', '13', '14', '15', '16', '17', '18', '19', '20', '21',
            '22', '23', '24'
        ]
    },
    index=pd.date_range(
        start='2020-01-01',
        periods=24,
        freq=styp.DAILY,
        name=dsc.DATE
    )
)

TEST_DS1_NM = "test dataset 1"
TEST_DS1 = DataSet(name=TEST_DS1_NM,
                   descr="test",
                   dtype=dsc.TIME_SERIES,
                   stype=styp.MONTHLY,
                   cols=[Col(name=TEST_COL_NM,
                             type_=FLOAT64,
                             footnotes=dict())],
                   df=TEST_DF1)
TEST_DS_NAN = DataSet(
    name="test dataset NaN",
    descr="test",
    dtype=dsc.TIME_SERIES,
    stype=styp.MONTHLY,
    cols=[Col(name=TEST_COL_NM,
              type_=FLOAT64,
              footnotes=dict())],
    df=TEST_DF_NAN)
TEST_DS2 = DataSet(name="test ds 2",
                   descr="test",
                   dtype=dsc.TIME_SERIES,
                   stype=styp.MONTHLY,
                   cols=[Col(name=TEST_COL_NM,
                             type_=FLOAT64,
                             footnotes=dict())],
                   df=TEST_DF2)
TEST_DS_PCNT_CHANGE = DataSet(name="test ds pcnt change",
                              descr="test",
                              dtype=dsc.TIME_SERIES,
                              stype=styp.MONTHLY,
                              cols=[Col(name=TEST_COL_NM,
                                        type_=FLOAT64,
                                        footnotes=dict())],
                              df=TEST_DF_PCNT_CHANGE)
TEST_DS_MONTHLY = DataSet(name="test ds monthly",
                          descr="test",
                          dtype=dsc.TIME_SERIES,
                          stype=styp.MONTHLY,
                          cols=[Col(name=TEST_COL_NM,
                                    type_=FLOAT64,
                                    footnotes=dict())],
                          df=TEST_DF3)
TEST_DS_DAILY = DataSet(name="test ds daily",
                        descr="test",
                        dtype=dsc.TIME_SERIES,
                        stype=styp.DAILY,
                        cols=[Col(name=TEST_COL_NM,
                                  type_=FLOAT64,
                                  footnotes=dict())],
                        df=TEST_DF4)
TEST_DS_1MON = DataSet(name="test ds 1 month",
                       descr="test",
                       dtype=dsc.TIME_SERIES,
                       stype=styp.MONTHLY,
                       cols=[Col(name=TEST_COL_NM,
                                 type_=FLOAT64,
                                 footnotes=dict())],
                       df=TEST_DF1M)
TEST_DS_QUARTER = DataSet(name="test ds 1 month",
                          descr="test",
                          dtype=dsc.TIME_SERIES,
                          stype=styp.QUARTERLY,
                          cols=[Col(name=TEST_COL_NM,
                                    type_=FLOAT64,
                                    footnotes=dict())],
                          df=TEST_DF1Q)
TEST_DS_1YR = DataSet(name="test ds 1 year",
                      descr="test",
                      dtype=dsc.TIME_SERIES,
                      stype=styp.ANNUALLY,
                      cols=[Col(name=TEST_COL_NM,
                                type_=FLOAT64,
                                footnotes=dict())],
                      df=TEST_DF1Y)
TEST_DS_2YR = DataSet(name="test ds 2 years",
                      descr="test",
                      dtype=dsc.TIME_SERIES,
                      stype=styp.ANNUALLY,
                      cols=[Col(name=TEST_COL_NM,
                                type_=FLOAT64,
                                footnotes=dict())],
                      df=TEST_DF2Y)
TEST_DS_CURRENT_YR = DataSet(name="test ds 1 year",
                             descr="test",
                             dtype=dsc.TIME_SERIES,
                             stype=styp.ANNUALLY,
                             cols=[Col(name=TEST_COL_NM,
                                       type_=FLOAT64,
                                       footnotes=dict())],
                             df=TEST_DF_CURRENT_YR)

# TODO consider changing column type to our integer type?
TEST_DS_24DAYS = DataSet(name='test',
                         descr='test transform from monthly to yearly',
                         dtype=dsc.TIME_SERIES,
                         stype=styp.DAILY,
                         cols=[Col(name=TEST_COL_NM, type_=col.OBJECT)],
                         df=TEST_DF_24DAYS)
TEST_DS_1W_TUES = DataSet(name="test ds tues weekly",
                          descr="test",
                          dtype=dsc.TIME_SERIES,
                          stype=styp.WEEKLY,
                          cols=[Col(name=TEST_COL_NM,
                                    type_=FLOAT64,
                                    footnotes=dict())],
                          df=TEST_DF_1W_TUES)
TEST_DS_1W_FRI = DataSet(name="test ds fri weekly",
                         descr="test",
                         dtype=dsc.TIME_SERIES,
                         stype=styp.WEEKLY,
                         cols=[Col(name=TEST_COL_NM,
                                   type_=FLOAT64,
                                   footnotes=dict())],
                         df=TEST_DF_1W_FRI)


def get_test_dsers(dsers: DataSeries):
    """
    Does a deepcopy so one test doesn't f*(& up another one.
    """
    return copy.deepcopy(dsers)


def get_test_dset(dset: DataSet):
    """
    Does a deepcopy so one test doesn't f*(& up another one.
    """
    return copy.deepcopy(dset)


TEST_DSET_NM = 'test dset'
TEST_DSET_DESCR = 'test dset descr'


def make_test_dset(
    col_nms: List[str],
    data: List[List[str]],
    dates: List[str],
    stype: typing.Union[str, styp.SType],
) -> DataSet:
    """
    This function creates a time series DataSet for a test to use.

    For the purpose of keeping tests simple, readable, and to-the-point
    this function's signature should be kept as simple as possible.

    Parameters
    ----------
    col_nms : List[str]
        A list of column names. Must match the number of columns in data.
    data : List[List[str]]
        A list of lists. Each sub-list represents a row in the result
        DataSet.
    dates: List[str]
        A list of iso-formatted dates (Development hasn't hitherto added
        date*time* indexes, but when that comes, date*times* should
        probably be supported here too.)
    stype:
        A
    """
    return DataSet(
        name=TEST_DSET_NM,
        descr=TEST_DSET_DESCR,
        df=pd.DataFrame(
            data,
            columns=col_nms,
            index=pd.DatetimeIndex(dates),
        ),
        cols=[Col(name=col_nm) for col_nm in col_nms],
        dtype=dsc.TIME_SERIES,
        stype=stype,
    )


@ctxt.contextmanager
def mock_from_api_call(dset: DataSet):
    """
    For use in tests. Mocks the DataSet.from_api_call(...) method so that
    it returns the given dset.

    Syntax for use:

    with mock_from_api_call(<dset>):
        <code that relies on dset returned from DataSet.from_api_call(...)>
    """
    with mock.patch("dataset.from_api_call") as from_api_call:
        from_api_call.return_value = dset
        yield


def from_csv_file(file_path: typing.Union[str, pathlib.Path]) -> DataSet:
    """
    Creates a DataSet from a CSV file.
    """
    df = pd.read_csv(file_path, index_col=dsc.DATE)
    df.index = pd.to_datetime(df.index)
    return DataSet(
        name=str(file_path),
        descr=str(file_path),
        dtype=dsc.TIME_SERIES,
        stype=_infer_stype(df),
        df=df,
        cols=[
            Col(name=col_nm,
                type_=col.UNKNOWN) for col_nm in df
        ]
    )


def _infer_stype(df) -> styp.SType:
    stype_str = pd.infer_freq(df.index)
    # If the inferred frequency is '1X' where X is the frequency unit,
    # pandas omits the '1' and returns just 'X'. We add the '1' back
    # in this case.
    if not stype_str[0].isdigit():
        stype_str = '1' + stype_str
    return styp.SType(stype_str)


def join_rows(dss: List[DataSet], tags: List[str]) -> List[DataSet]:
    """
    Vertically joins any DataSet with a tag in the tags list. Other DataSets
    are returned unaffected.
    """
    rj_dss, dss = _split(dss, tags)
    rj_ds = _concat(rj_dss)
    dss.append(rj_ds)
    return dss


def _split(dss: List[DataSet],
           tags: List[str]) -> (List[DataSet], List[DataSet]):
    """
    Takes a list of DataSets. Sorts them into two lists: the left list contains
    those with tags in the tags parameter.
    """
    return ([ds for ds in dss if ds.tag in tags],
            [ds for ds in dss if ds.tag not in tags])


def _concat(dss: List[DataSet]) -> DataSet:
    """
    Vertically joins a list of DataSets.
    """
    return DataSet(
        name=" + ".join(ds.name for ds in dss),
        descr=" + ".join(ds.descr for ds in dss),
        cols=dss[0].cols,  # todo: reduce columns here
        df=pd.concat([ds.data for ds in dss], ignore_index=True)
    )


def join_cols(data_sets: List[DataSet]) -> DataSet:
    """
    Joins any number datasets of like dtype and stype.

    Parameters
    ----------
    data_sets : List[DataSet]
        One of the DataSets to be joined.

    Returns
    -------
    DataSet
        A new DataSet resulting from the join.
    """
    if len(data_sets) == 1:
        return data_sets[0]
    _validate_join(data_sets)
    return functools.reduce(lambda l, r: _merge(l, r), data_sets)


def _validate_join(data_sets: List[DataSet]):
    """
    Validate that all the to-be-joined data sets have like dtype and stype.
    """
    dtype = data_sets[0].dtype
    stype = data_sets[0].stype
    if any(dtype != dset.dtype for dset in data_sets):
        names = [dset.name for dset in data_sets]
        raise DTypeMismatchError(f"Could not join the DataSets {names} due to"
                                 f"mismatch in dtypes.")
    if any(stype != dset.stype for dset in data_sets):
        names = [dset.name for dset in data_sets]
        raise STypeMismatchError(f"Could not join DataSets {names} due to "
                                 f"mismatch in stypes.")
    if _no_common_index(data_sets):
        raise wz.NotImplemented("This join is not yet implemented.")


def _merge(ds1: DataSet,
           ds2: DataSet) -> DataSet:
    """
    Merge two DataFrames
    """
    join_key = pk.get_common_pk_nm(ds1.dtype, ds2.stype)
    _disamb_col_names(ds1, ds2)
    df = pd.merge(
        left=ds1.data,
        right=ds2.data,
        how='outer',
        on=join_key
    )
    cols = ds1.cols + ds2.cols
    return DataSet(
        name=_get_merge_name(ds1, ds2),
        descr=_get_merge_descr(ds1, ds2),
        dtype=ds1.dtype,
        stype=ds1.stype,
        our_hdrs=None,
        api_resp_hdrs=None,
        cols=cols,
        df=df
    )


def _disamb_col_names(ds1: DataSet, ds2: DataSet):
    """
    Disambiguate column names.
    ----------
    ds1
    ds2

    Returns
    -------

    """
    for colmn in ds1.cols:
        if colmn.get_name() in ds2.data:
            repeat_nm = colmn.get_name()
            _gen_new_col_nm(ds1, repeat_nm)
            _gen_new_col_nm(ds2, repeat_nm)


def _gen_new_col_nm(ds: DataSet, old_nm: str):
    ds.rename_col(old_nm, old_nm + f" (from {ds.name})")


def _get_merge_name(ds1: DataSet, ds2: DataSet):
    if ds1.name != ds2.name:
        return f'{ds1.name} + {ds2.name}'
    return ds1.name


def _get_merge_descr(ds1: DataSet, ds2: DataSet):
    if ds1.descr != ds2.descr:
        return f'{ds1.descr} + {ds2.descr}'
    return ds1.descr


def _no_common_index(dss: List[DataSet]) -> bool:
    indices = [dset.data.index for dset in dss]
    shared_idx = functools.reduce(
        lambda idx, other_idx: idx.intersection(other_idx),
        indices
    )
    return len(shared_idx) == 0


_FLOOR_METHODS = {
    (dsc.TIME_SERIES, tfmt.MONTH): DataSet._floor_month,
    (dsc.TIME_SERIES, tfmt.YEAR): DataSet._floor_year,
    (dsc.TIME_SERIES, tfmt.QUARTER): DataSet._floor_quarter,
}
# maps domain types to the default method used to transform
# a dataset from a longer time to a shorter one.
_L2S_METHODS = {
    dom.TOTAL: _l2s_div,
    dom.CUMULATIVE: _linear,
    dom.PCNT_CHANGE: _l2s_div,
    dom.DEFAULT: _fwd_fill,
    None: _fwd_fill
}
