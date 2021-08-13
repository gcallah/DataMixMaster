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
from datetime import datetime
from typing import List, Union, Optional

import numpy as np
import pandas as pd
import typing

import common.time_fmts as tfmt
import dataset.discover_key as dkey

from source.api import call, URL
from source.add_cols import add_cols
from source.response_parser import extract_df, ORIENTATION, DEF_ORIENTATION

# types of DataSets:
GEOGRAPHIC = 'geographic'
AGE = 'age'
TIME_SERIES = 'time series'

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
COL_TYPE = 'type'

# API Fields
API_COLS = 'cols'
API_RENAME = 'rename'
COL_DOMAIN_TYPES = 'col_domain_types'
DROP = 'drop'

# domain types
TOTAL = 'total'
CUMULATIVE = 'cumulative'
PCNT_CHANGE = 'percent change'

# Col fields
DOMAIN_TYPE = 'domain_type'
FOOTNOTES = 'footnotes'
SOURCE = 'source'
LINK = 'link'
DATA_DESCR = 'Data Description'
DEF_DATA_DESCR = 'unmodified'

# sort orders
ASC = 'asc'
DESC = 'desc'

ORDER = 'order'
DEF_JSON_ORIENT = 'index'
DEF_DS_NAME = 'Data Set'
DEF_DS_DESCR = 'Default Data Set'
DEF_ORDER = ASC

DATE = 'date'

# pandas
PANDAS_IDX_AXIS = 0
PANDAS_COL_AXIS = 1
YEAR_BEGIN_OFFSET = pd.tseries.offsets.YearBegin(1)
DATE_TIME_PD_TYPE = 'datetime64[ns]'
FLOAT64 = 'float64'
DEF_TYPE = FLOAT64
INT64 = 'int64'
PANDAS_INT64 = 'Int64'
VALID_LABELS = ['right', 'left']
VALID_CLOSED = ['right', 'left']
LINEAR = 'linear'

# Sampling functions:
MEAN = 'mean'
LAST = 'last'
FIRST = 'first'
SUM = 'sum'
DEF_ORIGIN = 'start_day'

#  a dict mapping (dtype, stype) to the standard API primary key name
#   for that dtype and stype
_TYPE_TO_PRIMARY_KEY = {
    (TIME_SERIES, tfmt.DAY): DATE,
    (TIME_SERIES, tfmt.WEEK): DATE,
    (TIME_SERIES, tfmt.BEG_MONTH): DATE,
    (TIME_SERIES, tfmt.END_MONTH): DATE,
    (TIME_SERIES, tfmt.QUARTER): DATE,
    (TIME_SERIES, tfmt.BEG_YEAR): DATE,
    (TIME_SERIES, tfmt.END_YEAR): DATE,
    (GEOGRAPHIC, POSTAL_CODE): POSTAL_CODE,
    (AGE, tfmt.END_YEAR): AGE
}

# constants dealing with keys:
KEY_TYPE = 'key_type'
DISCOVER = 1
BY_COL_NM = 2
MULTI_COL_DATETIME = 3
NO_OP = 4
DEF_KEY_TYPE = DISCOVER


def is_ascend(order):
    return order.lower() == ASC


def fmt_date_index(dset, index):
    date_format = tfmt.get_date_fmt(dset.stype)
    return index.strftime(date_format)


def get_common_pk_nm(dtype: str, stype: str) -> str:
    """
    Returns the common primary key name for a DataSet of the given type.

    Parameters
    ----------
    dtype : str
        the datatype
    stype : str
        the subtype

    Returns
    -------
    str
        The common name of the DataSet's primary key.
    """
    if dtype in (TIME_SERIES, AGE):
        return _TYPE_TO_PRIMARY_KEY[(dtype, stype[1:])]
        # the following doesn't work but why?
        # return tfmt.get_date_fmt(stype)
    else:
        # should make this a call also
        return _TYPE_TO_PRIMARY_KEY[(dtype, stype)]


def pk_by_col_nm(col_nm: str, df: pd.DataFrame):
    """
    Set col with col_nm as the DataFrame's index.
    """
    return df.set_index(col_nm)


def make_pk(api: dict, df: pd.DataFrame) -> pd.DataFrame:
    """
    Finds and creates a DataFrame's index from a DataFrame's columns.
    """
    key_type = api.get(KEY_TYPE, DEF_KEY_TYPE)
    ms = _KEY_TYPE_METHODS[key_type]
    for m in ms:
        df = m(api, df)
    return df


def _discover(api: dict, df: pd.DataFrame) -> pd.DataFrame:
    """
    Attempts to find and create a DataFrame's index using heuristics for the
    DataSet's dtype and stype.
    """
    return PKDiscover(
        api.get(DTYPE),
        api.get(STYPE)
    ).set_pk(df)


def _by_column_name(api: dict, df: pd.DataFrame) -> pd.DataFrame:
    return pk_by_col_nm(
        col_nm=api.get('pk_nm'),
        df=df
    )


def _multi_col_datetime(api: dict, df: pd.DataFrame) -> pd.DataFrame:
    return multi_col_date(
        api=api,
        df=df
    )


def _format(api: dict, df: pd.DataFrame) -> pd.DataFrame:
    """
    We rename the primary key to a common name to easily
    merge DataFrames later on.
    """
    common_pk_nm = get_common_pk_nm(api.get(DTYPE),
                                    api.get(STYPE))
    df.index = df.index.rename(common_pk_nm)
    _type_index(api.get(DTYPE), api.get(STYPE), df)
    return df


def _type_index(dtype, stype, df):
    """
    Type-casts DataFrame index.
    """
    if dtype == TIME_SERIES:
        df.index = pd.to_datetime(df.index)
        fmt = tfmt.get_date_fmt(stype)
        df.index = df.index.strftime(fmt)
        df.index = pd.to_datetime(df.index)
    return df


def _sort(_: dict, df: pd.DataFrame):
    """
    Sorts DataFrame index.
    """
    return df.sort_index()


_KEY_TYPE_METHODS = {
    DISCOVER: [_discover, _format, _sort],
    BY_COL_NM: [_by_column_name, _format, _sort],
    MULTI_COL_DATETIME: [_multi_col_datetime, _format, _sort],
    NO_OP: []
}


class PKDiscover:
    """
    The purpose of this class is to find and format a DataSet's primary key.

    The DataSet's data type and sub-type determines how to find and
    format the primary key. Hence this class must be initialized with that
    information.

    Parameters
    ----------
    dtype : str
        The DataSet's data type.
    stype : str
        The DataSet's sub type.
    """

    def __init__(self,
                 dtype: str,
                 stype: str):
        self.dtype = dtype
        self.stype = stype

    def set_pk(self,
               df: pd.DataFrame) -> pd.DataFrame:
        """
        Find and format the DataFrame's primary key.
        """
        pk = self._find_pk(df)
        return df.set_index(pk)

    def _find_pk(self,
                 df: pd.DataFrame) -> str:
        """
        Among columns with unique values, look for the best fit for the
        DataSet's dtype and stype.
        """
        # look at columns with only unique elements
        cols = [(nm, col) for nm, col in df.items() if dkey.is_unique(col)]

        # for each column measure distance from ideal primary key
        dists = map(lambda col: (col[0], self._distance(col[1])), cols)

        # remove null measurements
        dists = filter(lambda dist: dist[1] is not None, dists)

        # find the one with minimum dist
        min_col_dist = min(dists,
                           default=None,
                           key=lambda dist: dist[1])

        if not min_col_dist:
            raise Exception("Could not find primary key for DataSet.")

        # from that one, return col the column name
        return min_col_dist[0]

    def _distance(self,
                  series: pd.Series) -> float or None:
        """
        """
        if self.dtype == TIME_SERIES:
            return self._time_series_dist(series)
        elif self.dtype == GEOGRAPHIC:
            return self._postal_code_dist(series)
        elif self.dtype == AGE:
            return self._age_dist(series)
        else:
            return None

    def _time_series_dist(self,
                          series: pd.Series) -> float or None:
        """
        Compute closeness to DataSet's period.

        So if the period is "1 year" and the series' values are
        [2018-01-01, 2019-01-01, 2020-01-01] then we should a number
        close to 0. (In this case the value may not be exactly 0,
        because the computation takes account for the fact that "365 days"
        isn't exactly equal to "1 year.")

        But if the period is "1 year" and the series values are
        [1990-01-01, 2000-01-01, 2010-01-01], the return value will be
        near 10.
        """
        try:
            casted_series = series.astype(DATE_TIME_PD_TYPE)
        except (ValueError, TypeError):
            # can't convert; therefore column probably isn't the primary key
            return None

        # from each element of the series subtract the next element
        delta = casted_series.subtract(casted_series.shift(-1))

        n, p = dkey.parse_period_code(self.stype)
        period = np.timedelta64(n, p)

        dists = abs(delta / period) - 1
        return abs(dists.mean())

    def _postal_code_dist(self,
                          series: pd.Series) -> float or None:
        """
        U.S. Postal codes are either five digits or ten digits w/ dash.

        If it matches this criterion, return 0. Else 1.
        """
        try:
            matches_zip_pattern = series.apply(
                lambda x:
                x is None
                or len(x) == 5
                or (len(x) == 10 and '-' in x)).all()

        except TypeError:  # raised if len(...) does not apply
            return None

        if matches_zip_pattern:
            return 0

        return None

    def _age_dist(self,
                  series: pd.Series) -> float or None:
        """
        Currently this checks only if the ages are 1 unit apart.
        """
        try:
            casted_series = series.astype('int64')
        except (ValueError, TypeError):
            # can't convert; therefore column probably isn't the primary key
            return None

        # from each element of the series subtract the next element
        delta = casted_series.subtract(casted_series.shift(-1))
        n = int(self.stype[0])
        dists = delta - n

        return dists.mean()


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


def multi_col_date(api: dict, df: pd.DataFrame) -> pd.DataFrame:
    """
    Sets DataFrame index for Time Series DataSets where the index is spread
    over multiple columns.
    """
    pk_toks = api.get(PK_TOKENS)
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
    # temporarily, in order to avoid circular import:
    from source.data_set import PANDAS_COL_AXIS
    # ultimately, re-org code to avoid the above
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


class Col(object):
    """
    Contains metadata about a DataSet's column.

    Attributes
    ----------
    name: str
        The column's name.
    type_: str
        The column's computer type. (e.g. 'float64', 'int64', 'obj', etc.)
    domain_type: str
        The column's domain type. (e.g. 'total', 'percent', 'dollar', etc.)
    footnotes: dict
    """
    def __init__(self,
                 name: str,
                 type_: str = None,
                 domain_type: str = None,
                 footnotes: dict = None):
        self.name = name
        self.type_ = type_
        self.domain_type = domain_type
        self.footnotes = footnotes if footnotes else dict()

    def __str__(self):
        return repr(self)

    def __repr__(self):
        return json.dumps(self.to_json(), indent=4)

    def __eq__(self, other):
        return all([self.name == other.name,
                    self.type_ == other.type_,
                    self.domain_type == other.domain_type,
                    self.footnotes == other.footnotes])

    def __hash__(self):
        return hash(
            (self.name,
             self.type_ or "",
             self.domain_type or "",
             str(self.footnotes) or "")
        )

    def to_json(self) -> dict:
        return {NAME: self.name,
                COL_TYPE: self.type_,
                DOMAIN_TYPE: self.domain_type,
                FOOTNOTES: self.footnotes}

    @classmethod
    def from_json(cls, json_dict):
        return cls(name=json_dict.get(NAME),
                   type_=json_dict.get(COL_TYPE),
                   domain_type=json_dict.get(DOMAIN_TYPE),
                   footnotes=json_dict.get(FOOTNOTES))

    def copy(self):
        return Col(
            name=self.name,
            type_=self.type_,
            domain_type=self.domain_type,
            footnotes=self.footnotes.copy()
        )


class DataSeries(object):
    """
    Our wrapper around a pandas (for now) Series.
    """
    def __init__(self, series):
        self.series = series
        self._FLOOR_METHODS = {
            (TIME_SERIES, 'M'): self._floor_month,
            (TIME_SERIES, 'Y'): self._floor_year
        }

    def interpolate(self, method=LINEAR):
        self.series.interpolate(LINEAR)

    def floor(self, dtype, freq: str):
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
        if (dtype, tfmt.get_unit(freq)) in self._FLOOR_METHODS:
            func = self._FLOOR_METHODS[(dtype, tfmt.get_unit(freq))]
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


class DataSet(object):
    """This class represents a distinct collection of data.

    API responses, user-uploaded data, or merges of two DataSets all
    are parsed and stored as a DataSet.

    Attributes
    ----------
    name : str
        The name of the DataSet.
    descr : str
        A description of the DataSet.
    tag : str
        An identifying tag used to refer to a DataSet in an AQL statement
    cols : List[Col]
        A list of the DataSet's columns and metadata about the columns.
        The column's name is unique per DataSet.
    data : pandas.DataFrame
        A Pandas Dataframe
    dtype : str
        The datatype. Examples - "time series", "geographic", "age".
    stype : str
        The sub-type. Examples - "yearly", "postal code".
    our_hdrs : dict
        The API request headers (if the DataSet was made from an API response).
    api_resp_hdrs : dict
        The API response headers (if the DataSet was made from an API
        response).
    order : str
        The intended sort order.
    """
    def __init__(self,
                 name: str,
                 descr: str,
                 tag: str = None,
                 dtype: str = None,
                 stype: str = None,
                 our_hdrs: dict = None,
                 api_resp_hdrs: dict = None,
                 cols: List[Col] = None,
                 df: Optional[pd.DataFrame] = None,
                 orientation: str = None,
                 order: str = None):
        self.name = name
        self.descr = descr
        self.tag = tag
        self.cols = cols
        self.dtype = dtype
        self.stype = stype
        self.our_hdrs = our_hdrs
        self.api_resp_hdrs = api_resp_hdrs
        self.orientation = orientation or DEF_ORIENTATION
        self.order = order or DEF_ORDER
        self.data = df.sort_index(ascending=(self.order.lower() == ASC)) \
            if (df is not None) else None
        self._FLOOR_METHODS = {
            (TIME_SERIES, 'M'): DataSet._floor_month,
            (TIME_SERIES, 'Y'): DataSet._floor_year
        }
        # maps domain types to the default method used to transform
        # a dataset from a longer time to a shorter one.
        self._L2S_METHODS = {
            TOTAL: self._l2s_div,
            CUMULATIVE: self._linear,
            PCNT_CHANGE: self._l2s_div,
            None: self._fwd_fill
        }

    def __contains__(self, col_nm):
        """
        Does this DataSet contain a column named col_nm?
        """
        return col_nm in [col.name for col in self.cols]

    def __len__(self):
        """
        Returns the number of rows in the data.
        """
        if self.data is None:
            return 0
        return len(self.data.index)

    def __str__(self):
        return "\n".join([
            f'name = {self.name}',
            f'descr = {self.descr}',
            f'tag = {self.tag}',
            f'cols = {self.cols}',
            f'data = {self.data}',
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
        if self.data is None:
            ret = ret and self.data is None and other.data is None
        else:
            ret = ret and self.data.equals(other.data)
        ret = ret and self.dtype == other.dtype
        ret = ret and self.stype == other.stype
        ret = ret and self.orientation == other.orientation
        ret = ret and self.order == other.order
        return ret

    def is_time_series(self):
        return self.dtype == TIME_SERIES

    def get_col(self, nm: str):
        """
        Gets a column by name.
        """
        cols = [col for col in self.cols if col.name == nm]
        if not cols:
            return None
        return cols[0]

    @classmethod
    def from_api_call(cls, api_id: Union[str, int]):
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
        if api.get(API_COLS):
            _drop_cols(api, df)
            df = make_pk(api, df)
            cols = _cols_from_api_call(api, df)
            _rename_cols(api, df, cols)
        else:
            df = _drop_cols_deprecated(api, df)
            df = add_cols(api, df)
            df = _rename_cols_deprecated(api, df)
            df = make_pk(api, df)
            cols = _cols_from_api_call_deprecated(api, df)
        return cls(api.get(NAME),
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
                   orientation=api.get(ORIENTATION))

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
        stype = ds_json[STYPE]
        df = pd.read_json(json.dumps(ds_json[DATA]), orient=DEF_JSON_ORIENT)
        df.index = df.index.astype('string')
        if dtype == TIME_SERIES:
            df.index = pd.to_datetime(df.index)
        # TODO: the index doesn't get a name from the json
        # find and use the common primary key name for it
        cols = [Col.from_json(col_json) for col_json in ds_json[COLS]]
        for col in cols:
            if col.type_:
                if col.type_ == 'Int64':
                    df[col.name] = df[col.name].astype('float64')
                df[col.name] = df[col.name].astype(col.type_)
        return cls(ds_json[NAME],
                   ds_json[DESCR],
                   dtype=dtype,
                   stype=stype,
                   cols=cols,
                   df=df,
                   orientation=ds_json.get(ORIENTATION),
                   order=ds_json.get(ORDER))

    def to_json(self) -> dict:
        """
        Returns
        -------
        dict
            The DataSet as a jsonifiable dict.
        """
        return {
            NAME: self.name,
            DESCR: self.descr,
            TAG: self.tag,
            DTYPE: self.dtype,
            STYPE: self.stype,
            OUR_HDRS: self.our_hdrs,
            API_RESP_HDRS: self.api_resp_hdrs,
            COLS: self._cols_to_json(),
            DATA: self._data_to_json(),
            ORIENTATION: self.orientation,
            ORDER: self.order
        }

    def _cols_to_json(self) -> List[dict]:
        """
        Represent our Cols as a jsonifiable list.
        """
        if not self.cols:
            return []
        return [col.to_json() for col in self.cols]

    def _data_to_json(self) -> dict or None:
        """
        Represent our data as a jsonifiable dict.
        """
        if self.data is None:
            return None
        df = self.data.copy(deep=True)
        if self.dtype == TIME_SERIES:
            date_format = tfmt.get_date_fmt(self.stype)
            df.index = df.index.strftime(date_format)
        json_str = df.to_json(orient=DEF_JSON_ORIENT)
        return json.loads(json_str)

    def to_csv(self) -> str:
        """
        Returns
        -------
        str
            Returns our DataSet's data as a csv-formatted string.
        """
        if self.dtype == TIME_SERIES:
            date_format = tfmt.get_date_fmt(self.stype)
            self.data.index = self.data.index.strftime(date_format)
        return self.data.to_csv()

    def iterrows(self):
        return self.data.iterrows()

    def set_title(self, new_title):
        self.name = new_title
        return self

    def select_rows(self, cond):
        """
        Alters this DataSet to contain only data rows meeting cond.
        """
        self.data.query(cond, inplace=True)

    def select_col(self, name):
        # why a list comprehension? do we have > 1 col with same
        # name ever?
        self.cols = [col for col in self.cols if col.name == name]
        # TODO: custom exception when not one matching col
        self.data = self.data[[name]]

    def rename_col(self, old_nm, new_nm):
        col = self.get_col(old_nm)
        col.name = new_nm
        self.data = self.data.rename(columns={old_nm: new_nm})

    def shift_index(self, shift: str):
        """
        Adds shift amount to index.
        """
        self.data.index = (self.data.index
                           + pd.Timedelta(value=int(shift[0]),
                                          unit=shift[1]))

    def copy(self):
        return DataSet(
            name=self.name,
            descr=self.descr,
            tag=self.tag,
            dtype=self.dtype,
            stype=self.stype,
            our_hdrs=self.our_hdrs,
            api_resp_hdrs=self.api_resp_hdrs,
            cols=[col.copy() for col in self.cols],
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

    def convert_cols(self, new_type):
        for col in self.cols:
            col.type_ = new_type
        if new_type in (FLOAT64, INT64, PANDAS_INT64):
            self.rm_non_num_rows()
            # There is a Pandas bug with converting strings to Int64.
            # The workaround we use here is from StackOverflow answer
            # https://stackoverflow.com/a/60024263/9725898
            # which has links to more information on the bug.
            # TODO: seek less kludgy work-around;
            # check if pandas fixed this
            self.data = self.data.astype(FLOAT64)
        self.data = self.data.astype(new_type)

    def rm_non_num_rows(self):
        """
        Removes all rows with non-numeric entries.
        """
        # Q: should this removal be an AQL option?
        # Q: should this removal be added to Column footnotes?
        for col_nm in self.data:
            self.data[col_nm] = pd.to_numeric(
                self.data[col_nm], errors='coerce'
            )
        self.data = self.data.dropna()

    def format_cols(self, fmt):
        for col_nm in self.data:
            self.data[col_nm] = self.data[col_nm].map(lambda x: f'{x:{fmt}}')
            col = self.get_col(col_nm)
            # why do we make the new type 'object'?
            col.type_ = 'object'

    def longer_time_to_shorter(self, freq: str, func: str = None):
        """
        Breakout data to fit a shorter time frame.
        Right now, FWD_FILL is our only func!
        """
        self.data = pd.concat([
            self._l2s_col(
                col_nm,
                self.dtype,
                func,
                freq,
            )
            for col_nm in self.data
        ], axis=PANDAS_COL_AXIS)
        self.stype = freq

    def _linear(self,
                series: pd.Series,
                dtype: str,
                freq: str,
                stype: str) -> pd.Series:
        diff = series.iloc[1] - series.iloc[0] if len(series) > 1 else 0
        series = DataSet._reindex(series, freq, stype)
        dsers = DataSeries(series=series)
        dsers.floor(dtype, freq)
        series = dsers.series
        series.iloc[0] = diff
        series = series.interpolate(LINEAR)
        return series

    @staticmethod
    def _l2s_div_beg(series: pd.Series, freq: str, stype: str) -> pd.Series:
        old_unit = tfmt.get_unit(stype)
        old_freq = tfmt.get_freq(stype)
        new_unit = tfmt.get_unit(freq)
        new_freq = tfmt.get_freq(freq)
        pcf = tfmt.period_conv_factor(
            old_unit=old_unit,
            old_freq=old_freq,
            new_unit=new_unit,
            new_freq=new_freq
        )
        beg = tfmt.beg_period(tfmt.get_unit(stype), tfmt.get_freq(stype))
        return series[series.index < str(beg)] * pcf

    @staticmethod
    def _l2s_div_current(series: pd.Series, freq: str,
                         stype: str) -> pd.Series:
        """
        ** DEVELOPMENT IN PROGRESS **

        If we are part-way through a period, evenly divide into shorter
        component periods up to "now."

        So for example, suppose "now" is August 9th, 2021, and we're
        transforming a 1Y time series to a 1M. We should not divide year's
        value into 12 equal portions. Rather, we should divide them into seven
        equal parts ending in July.
        """
        old_unit = tfmt.get_unit(stype)
        old_freq = tfmt.get_freq(stype)
        new_unit = tfmt.get_unit(freq)
        new_freq = tfmt.get_freq(freq)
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
        series = series[series.index < str(tfmt.now())]
        return series[series.index >= str(beg)] * pcf

    @staticmethod
    def _fwd_fill(series: pd.Series,
                  dtype: str,
                  freq: str,
                  stype: str) -> pd.Series:
        # convert date index to period index in pandas:
        series = series.to_period(freq=stype)
        # because we need a period index to do this:
        series = series.resample(freq).ffill()
        # convert period index back to date index in pandas:
        series.index = series.index.to_timestamp()
        return series

    @staticmethod
    def _reindex(series: pd.Series, freq: str, stype: str) -> pd.Series:
        """
        Reindexes a *series* to the new freq.
        """
        end = series.index[-1].to_pydatetime()
        start = tfmt.beg_period(tfmt.get_unit(stype), tfmt.get_freq(stype),
                                series.index[0].to_pydatetime())
        new_index = pd.date_range(start, end, freq=freq)
        return series.reindex(new_index)

    @staticmethod
    def _l2s_div(series: pd.Series,
                 dtype: str,
                 freq: str,
                 stype: str) -> pd.Series:
        """
        Evenly divide's the longer period's value into the smaller periods.
        """
        series = DataSet._fwd_fill(series, dtype, freq, stype)
        return pd.concat(
            [DataSet._l2s_div_beg(series, freq, stype),
             DataSet._l2s_div_current(series, freq, stype)],
            axis=PANDAS_IDX_AXIS
        )

    def _l2s_col(self,
                 col_nm: str,
                 dtype: str,
                 func: str,
                 freq: str) -> pd.Series:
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
        freq: str
            the desired frequency
        """
        col = self.get_col(col_nm)
        # out of caution, make a deep copy of the series
        # todo: determine if this is really necessary
        series = copy.deepcopy(self.data[col_nm])
        # todo: use the func arg if given one
        func = self._L2S_METHODS[col.domain_type]
        return func(series, dtype, freq, self.stype)

    def shorter_time_to_longer(self,
                               freq: str,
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

        origin = _prepare_origin(self, freq, origin)
        self.data = pd.concat([
            _s2l_col(
                self.get_col(col_nm),
                self.data[col_nm],
                freq,
                func,
                origin,
                label,
                closed
            )
            for col_nm in self.data
        ], axis=PANDAS_COL_AXIS)
        self.stype = freq
        self._floor()

    def set_period(self, unit: str, freq: int):
        self.stype = str(freq) + unit

    def get_time_unit(self):
        return self.stype[tfmt.UNIT_LOC]

    def get_time_freq(self):
        return int(self.stype[tfmt.FREQ_LOC])

    @staticmethod
    def _floor_month(indexable: typing.Union[pd.DataFrame, pd.Series]):
        """
        Adjust index dates back to the first of the month.
        """
        indexable.index = (indexable.index
                           - pd.to_timedelta(indexable.index.day - 1,
                                             unit='d'))

    @staticmethod
    def _floor_year(indexable: typing.Union[pd.DataFrame, pd.Series]):
        """
        Adjust index dates back to the first of the year.
        """
        indexable.index = indexable.index - YEAR_BEGIN_OFFSET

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
        if (self.dtype, self.get_time_unit()) in self._FLOOR_METHODS:
            func = self._FLOOR_METHODS[(self.dtype, self.get_time_unit())]
            func(self.data)


def _cols_from_api_call(api: dict,
                        df: pd.DataFrame) -> typing.List[Col]:
    col_nms = list(df) if df is not None else []
    footnotes = {
        SOURCE: api.get(SOURCE) or api.get(DESCR),
        LINK: api.get(LINK) or api.get(URL),
        DATA_DESCR: api.get(DATA_DESCR, DEF_DATA_DESCR)
    }
    cols = [
        Col(
            name=col_nm,
            domain_type=_get_domain_type(col_nm, api.get(API_COLS, {})),
            footnotes=footnotes
        )
        for col_nm in col_nms
    ]
    return cols


def _get_domain_type(col_nm: str, api_cols: dict):
    if col_nm in api_cols and DOMAIN_TYPE in api_cols[col_nm]:
        return api_cols[col_nm][DOMAIN_TYPE]
    return None


def _cols_from_api_call_deprecated(api: dict,
                                   df: pd.DataFrame) -> typing.List[Col]:
    col_nms = list(df) if df is not None else None
    footnotes = {SOURCE: api.get(SOURCE) or api.get(DESCR),
                 LINK: api.get(LINK) or api.get(URL),
                 DATA_DESCR: api.get(DATA_DESCR, DEF_DATA_DESCR)}
    return [
        Col(
            name=col_nm,
            footnotes=footnotes
        )
        for col_nm in col_nms
    ]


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
DOMAIN_TYPE_TO_S2L_METHOD = {
    TOTAL: SUM,
    CUMULATIVE: LAST,
    PCNT_CHANGE: _agg_pcnt_change,
    None: MEAN,
}


def _s2l_col(col: Col,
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
        func = DOMAIN_TYPE_TO_S2L_METHOD[col.domain_type]
    try:
        series = series.astype(FLOAT64)
        col.type_ = FLOAT64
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


def _rename_cols(
        api: dict,
        df: pd.DataFrame,
        cols: typing.List[Col]
):
    """
    Rename a Dataframe's columns and a DataSet's columns.
    """
    api_cols = api.get(API_COLS)
    for col in cols:
        if col.name in api_cols and API_RENAME in api_cols[col.name]:
            new_name = api_cols[col.name][API_RENAME]
            df.rename(
                columns={col.name: new_name},
                inplace=True
            )
            col.name = new_name


def _rename_cols_deprecated(
        api: dict,
        df: pd.DataFrame) -> pd.DataFrame:
    """
    Rename DataFrame columns.
    """
    return df.rename(columns=api.get(RENAME_COLS, {}))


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

TEST_DF1 = pd.DataFrame(columns=[TEST_COL_NM],
                        data=[1, 2],
                        index=pd.date_range('2020-01-01',
                                            periods=2, freq='1M', name=DATE))
TEST_DF2 = pd.DataFrame(columns=[TEST_COL_NM],
                        data=[3, 2],
                        index=pd.date_range('2020-01-01',
                                            periods=2, freq='1M', name=DATE))
TEST_DF3 = pd.DataFrame(columns=[TEST_COL_NM],
                        data=[24, 20, 16, 8, 4, 0],
                        index=pd.date_range('2020-01-01',
                                            periods=6, freq='1M', name=DATE))
TEST_DF4 = pd.DataFrame(columns=[TEST_COL_NM],
                        data=[1] * 24,
                        index=pd.date_range('2020-01-01',
                                            periods=24, freq='1D', name=DATE))
TEST_DF_PCNT_CHANGE = pd.DataFrame(
    columns=[TEST_COL_NM],
    data=[0.1, 0.5, -0.7, 0.0, 1.1, -0.2],
    index=pd.date_range('2020-01-01',
                        periods=6, freq='1M', name=DATE))
TEST_DF1M = pd.DataFrame(columns=[TEST_COL_NM],
                         data=[24],
                         index=pd.date_range('2020-02-15',
                                             periods=1, freq='1M', name=DATE))
TEST_DF1Y = pd.DataFrame(columns=[TEST_COL_NM],
                         data=[24],
                         index=pd.date_range('2020-03-15',
                                             periods=1, freq='1Y', name=DATE))
TEST_DF2Y = pd.DataFrame(columns=[TEST_COL_NM],
                         data=[24, 36],
                         index=pd.date_range('2020-03-15',
                                             periods=2, freq='1Y', name=DATE))
TEST_DF_CURRENT_YR = pd.DataFrame(
    columns=[TEST_COL_NM],
    data=[24],
    index=pd.date_range(f'{tfmt.now().year}-03-15',
                        periods=1, freq='1Y', name=DATE))

TEST_DS1 = DataSet(name="test dataset 1",
                   descr="test",
                   dtype=TIME_SERIES,
                   stype='1M',
                   cols=[Col(name=TEST_COL_NM,
                             type_='float64',
                             footnotes=dict())],
                   df=TEST_DF1)
TEST_DS2 = DataSet(name="test ds 2",
                   descr="test",
                   dtype=TIME_SERIES,
                   stype='1M',
                   cols=[Col(name=TEST_COL_NM,
                             type_='float64',
                             footnotes=dict())],
                   df=TEST_DF2)
TEST_DS_PCNT_CHANGE = DataSet(name="test ds pcnt change",
                              descr="test",
                              dtype=TIME_SERIES,
                              stype='1M',
                              cols=[Col(name=TEST_COL_NM,
                                        type_='float64',
                                        footnotes=dict())],
                              df=TEST_DF_PCNT_CHANGE)
TEST_DS_MONTHLY = DataSet(name="test ds monthly",
                          descr="test",
                          dtype=TIME_SERIES,
                          stype='1M',
                          cols=[Col(name=TEST_COL_NM,
                                    type_='float64',
                                    footnotes=dict())],
                          df=TEST_DF3)
TEST_DS_DAILY = DataSet(name="test ds daily",
                        descr="test",
                        dtype=TIME_SERIES,
                        stype='1D',
                        cols=[Col(name=TEST_COL_NM,
                                  type_='float64',
                                  footnotes=dict())],
                        df=TEST_DF4)
TEST_DS_1MON = DataSet(name="test ds 1 month",
                       descr="test",
                       dtype=TIME_SERIES,
                       stype='1M',
                       cols=[Col(name=TEST_COL_NM,
                                 type_='float64',
                                 footnotes=dict())],
                       df=TEST_DF1M)
TEST_DS_1YR = DataSet(name="test ds 1 year",
                      descr="test",
                      dtype=TIME_SERIES,
                      stype='1Y',
                      cols=[Col(name=TEST_COL_NM,
                                type_='float64',
                                footnotes=dict())],
                      df=TEST_DF1Y)
TEST_DS_2YR = DataSet(name="test ds 2 years",
                      descr="test",
                      dtype=TIME_SERIES,
                      stype='1Y',
                      cols=[Col(name=TEST_COL_NM,
                                type_='float64',
                                footnotes=dict())],
                      df=TEST_DF2Y)
TEST_DS_CURRENT_YR = DataSet(name="test ds 1 year",
                             descr="test",
                             dtype=TIME_SERIES,
                             stype='1Y',
                             cols=[Col(name=TEST_COL_NM,
                                       type_='float64',
                                       footnotes=dict())],
                             df=TEST_DF_CURRENT_YR)


def get_test_dset(dset: DataSet):
    return copy.deepcopy(dset)


def from_csv_file(file_path: typing.Union[str, pathlib.Path]) -> DataSet:
    """
    Creates a DataSet from a CSV file.
    """
    df = pd.read_csv(file_path, index_col='date')
    df.index = pd.to_datetime(df.index)
    return DataSet(
        name=str(file_path),
        descr=str(file_path),
        dtype=TIME_SERIES,
        stype=_infer_stype(df),
        df=df,
        cols=[Col(name=col_nm) for col_nm in df]
    )


def _infer_stype(df):
    stype = pd.infer_freq(df.index)
    # If the inferred frequency is '1X' where X is the frequency unit,
    # pandas omits the '1' and returns just 'X'. We add the '1' back
    # in this case.
    if not stype[0].isdigit():
        stype = '1' + stype
    return stype


def _prepare_origin(ds: DataSet, freq: str, origin: str):
    """
    In order to resample, the origin should be a datetime.

    Sometimes the client may pass a non-datetime origin, such as "Tuesday".
    Here we translate those kinds of inputs to datetimes.
    """
    if tfmt.is_weekly(tfmt.get_unit(freq), tfmt.get_freq(freq)) \
            and origin.lower() in tfmt.DOW_TO_ISO_CODE:
        fmt = tfmt.get_date_fmt(freq)
        first_date = ds.data.index[0].strftime(fmt)
        origin = tfmt.day_of_week_origin(weekday=origin,
                                         ref_date=first_date)
    return origin
