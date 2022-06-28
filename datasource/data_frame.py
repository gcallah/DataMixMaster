
"""
Starting to encapsulate Pandas DataFrames in this module.
Down the road, this module should be the "thingie" that holds
a DataSet's data, and the underlying representation (e.g., a
pandas DataFrame) should be hidden from all the rest of the code.
"""

from copy import deepcopy
from datetime import datetime
import json

import pandas as pd

import datasource.col as col
import datasource.discover_key as dkey
import datasource.dtype as dtyp
import datasource.stype as styp
import datasource.primary_key as pk
import datasource.time_fmts as tfmt
import datasource.sort_order as sord

# Pandas constants:
IDX_AXIS = 0
COL_AXIS = 1
YEAR_BEGIN_OFFSET = pd.tseries.offsets.YearBegin(1)
LINEAR = 'linear'
FLOAT64 = col.FLOAT64
INT64 = col.INT64
PANDAS_INT64 = col.PANDAS_INT64
VALID_LABELS = ['right', 'left']
VALID_CLOSED = VALID_LABELS
REINDEX_METHOD = 'bfill'
REINDEX_LIMIT = 1
PANDAS_TABLE_ORIENT_DATA = 'data'
DEF_DF_JSON_ORIENT = 'index'
CSV_HDR_DEFAULT = 'infer'
MAKE_NAN = 'coerce'
OUTER_JOIN = 'outer'
PD_DAY = 'd'

# constants dealing with keys:
KEY_TYPE = pk.KEY_TYPE
DISCOVER = pk.DISCOVER
BY_COL_NM = pk.BY_COL_NM
MULTI_COL_DATETIME = pk.MULTI_COL_DATETIME
NO_OP = pk.NO_OP
DEF_KEY_TYPE = pk.DEF_KEY_TYPE
PK_FMT = 'pk_fmt'

DTYPE = dtyp.DTYPE
STYPE = styp.STYPE

STATS_SEP = '\t'

DEF_DATE_INDEX_NM = 'Date'


class DateIndex():
    """
    This class holds date indices, which, right now, happen
    to be pandas indices.
    """
    def __init__(self, dates=None, start=None, end=None, freq=None,
                 periods=None, name=DEF_DATE_INDEX_NM):
        if freq:
            if not styp.is_valid_stype(freq):
                raise ValueError(f'Bad stype sent to DateIndex: {freq}')
        self.freq = freq
        if start is not None and end is not None:
            if not start < end:
                raise ValueError('Start date must be before end date: '
                                 + f'{start=}, {end=}')
        print(f'{start=}, {end=}, {freq=}, {periods=}')
        self.index = pd.date_range(start=start, end=end,
                                   freq=freq, periods=periods,
                                   name=name)

    def __iter__(self):
        return iter(self.index)

    def set_name(self, name):
        self.index.name = name

    def get_index(self):
        """
        Ultimately, we'd like to NOT "emit" the index...
        but one step at a time!
        """
        return self.index

    def get_str_dates(self):
        date_fmt = tfmt.get_date_fmt(styp.SType(self.freq))
        return self.index.strftime(date_fmt).to_list()


class DataSeries():
    """
    Our wrapper around a pandas (for now) Series.
    This is partially implemented and not much used yet.
    And, of course, it must NOT require a pd.DataSeries
    as input, or it is not a wrapper at all!
    """
    def __init__(self, series: pd.Series):
        self.series = series
        self._FLOOR_METHODS = {
            (dtyp.TIME_SERIES, 'M'): self._floor_month,
            (dtyp.TIME_SERIES, 'Y'): self._floor_year
        }

    def restrict(self, beg=None, end=None):
        """
        Restricts the domain of a DataSeries to the given bounds.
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
        dt_range = DateIndex(start=start, end=end, freq=stype_str)
        dt_range.set_name(pk.get_common_pk_nm(dtype, old_stype))
        self.series = self.series.reindex(
            dt_range.get_index(),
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
                             - get_day_diff(self.series.index.day - 1))

    def _floor_year(self):
        """
        Adjust index dates back to the first of the year.
        """
        self.series.index = self.series.index - YEAR_BEGIN_OFFSET


class DataFrame():
    """
    This class will both wrap and simplify our usage of pandas DataFrames.
    """

    @classmethod
    def from_html(cls, text, table_num=0):
        """
        Pandas returns a list of DataFrames, one for each
        table. We grab the first one.
        """
        return cls(pd_df=pd.read_html(text)[table_num])

    @classmethod
    def from_csv(cls, path, header=CSV_HDR_DEFAULT, index_col=None):
        """
        Read CSV return a DataFrame.
        """
        pd_df = pd.read_csv(path, header=header, index_col=index_col)
        pd_df.index = pd.to_datetime(pd_df.index)
        return cls(pd_df=pd_df)

    @classmethod
    def from_json(cls, json_str, adj_index=True, dtype=dtyp.TIME_SERIES,
                  orient=DEF_DF_JSON_ORIENT):
        """
        Read JSON return a DataFrame.
        """
        pd_df = pd.read_json(json_str, orient=orient)
        if adj_index:
            pd_df.index = pd_df.index.astype('string')
            if dtype == dtyp.TIME_SERIES:
                pd_df.index = pd.to_datetime(pd_df.index)
        return cls(pd_df=pd_df)

    def __init__(self, cols=None, data=None, index=None, pd_df=None):
        self.dindex = None
        if pd_df is not None:
            self.pd_df = pd_df
        else:
            pd_index = None
            if index is not None:
                self.dindex = index
                pd_index = index.get_index()
            self.pd_df = pd.DataFrame(columns=cols,
                                      data=data,
                                      index=pd_index)

    def __len__(self):
        return len(self.pd_df.index)

    def __str__(self):
        return str(self.pd_df)

    def __eq__(self, other):
        return self.pd_df.equals(other.pd_df)

    def __iter__(self):
        return iter(self.pd_df)

    def __getitem__(self, col_nm):
        return self.pd_df[col_nm]

    def __setitem__(self, col_nm, new_val):
        self.pd_df[col_nm] = new_val

    def copy(self):
        return DataFrame(pd_df=self.pd_df.copy())

    def iterrows(self):
        return self.pd_df.iterrows()

    def select_rows(self, cond):
        """
        Alters this DataFrame to contain only data rows meeting cond.
        """
        self.pd_df.query(cond, inplace=True)

    def filter_start(self, start):
        """
        Filter out rows where index < start.
        """
        self.pd_df = self.pd_df[self.pd_df.index >= start]

    def rename_col(self, old_nm, new_nm):
        self.pd_df = self.pd_df.rename(columns={old_nm: new_nm})

    def reduce_to_1_col(self, name):
        self.pd_df = self.pd_df[[name]]

    def drop_row(self, index):
        self.pd_df.drop(index, inplace=True)

    def drop_cols(self, col_list):
        return self.pd_df.drop(labels=col_list, axis=COL_AXIS, inplace=True)

    def rename_cols(self, rename_dict):
        self.pd_df.rename(columns=rename_dict, inplace=True)

    def reverse_rows(self):
        self.pd_df = self.pd_df[::-1]

    def set_index(self, new_index: str):
        return self.pd_df.set_index(new_index)

    def to_json(self, date_fmt=tfmt.DAY_MON_YEAR4,
                orient=DEF_DF_JSON_ORIENT):
        """
        This is probably not going to get called, since data_set
        json the data itself.
        """
        pd_df = self.pd_df.copy(deep=True)
        pd_df.index = pd_df.index.strftime(date_fmt)
        json_str = pd_df.to_json(orient=orient)
        return json.loads(json_str)

    def to_csv(self):
        return self.pd_df.to_csv()

    def get_index(self):
        return self.pd_df.index

    def get_index_name(self):
        return self.pd_df.index.name

    def get_val(self, col_nm, row_idx):
        return self.pd_df[col_nm][row_idx]

    def get_last_date(self):
        return tfmt.np_dt_to_str(self.pd_df.index.values[-1])

    def change_type(self, new_type):
        self.pd_df = self.pd_df.astype(new_type)

    def format_origin(self, fmt):
        return self.pd_df.index[0].strftime(fmt)

    def get_col_names(self):
        return list(self.pd_df)

    def is_col_all_null(self, col_nm):
        return self.pd_df[col_nm].isnull().all()

    def shift_dates(self, period: str):
        self.pd_df.index = self.pd_df.index + pd.Timedelta(period)

    def sort(self, order):
        self.pd_df = self.pd_df.sort_index(ascending=(sord.is_asc(order)))

    def calc_stats(self):
        stats = self.pd_df.describe()
        return stats.to_csv(sep=STATS_SEP, index=1)

    def calc_corrs(self):
        corr_df = self.pd_df.corr()
        return corr_df.to_csv(sep=STATS_SEP, index=1)

    def format_dates(self, fmt):
        self.pd_df.index = self.pd_df.index.strftime(fmt)

    def floor_month(self):
        idx = self.pd_df.index
        self.pd_df.index = (idx - get_day_diff(idx.day - 1))

    def floor_quarter(self):
        self.pd_df.index = self.pd_df.index.to_period(f'1{tfmt.QUARTER}')
        self.pd_df.index = self.pd_df.index.to_timestamp()

    def floor_year(self):
        self.pd_df.index = self.pd_df.index - YEAR_BEGIN_OFFSET

    def create_prim_key(self, api_info):
        key_type = api_info.get(KEY_TYPE, DEF_KEY_TYPE)
        if key_type == NO_OP:
            return
        if key_type == DISCOVER:
            self.pd_df = dkey.discover(api_info, self.pd_df)
        elif key_type == BY_COL_NM:
            self.pd_df = _by_column_name(api_info, self.pd_df)
        elif key_type == MULTI_COL_DATETIME:
            self.pd_df = _multi_col_datetime(api_info, self.pd_df)
        self.pd_df = _format(api_info, self.pd_df)
        self.pd_df = self.pd_df.sort_index()


def is_null(thing):
    return pd.isnull(thing)


def infer_stype(df) -> styp.SType:
    stype_str = pd.infer_freq(df.get_index())
    return styp.SType(stype_str)


def concat(objs, axis=IDX_AXIS, ignore_index=False):
    pd_objs = objs
    if isinstance(objs[0], DataFrame):  # We assume all objs are the same type!
        pd_objs = []
        for dframe in objs:
            pd_objs.append(dframe.pd_df)
    return DataFrame(pd_df=pd.concat(pd_objs,
                                     axis=axis,
                                     ignore_index=ignore_index))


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


def make_col_numeric(col, errors=MAKE_NAN):
    """
    We will write a test for this once we have our own DataFrame class.
    """
    return pd.to_numeric(col, errors=errors)


def merge_dframes(left, right, on, how=OUTER_JOIN):
    pd_df = pd.merge(left.pd_df, right.pd_df, how=how, on=on)
    return DataFrame(pd_df=pd_df)


def add_cols(cols_to_add: dict, df: pd.DataFrame):
    """
    Add user-specified columns to the DataFrame.
    `label` is a string that will be the col value throughout.
    """
    for col_nm, label in cols_to_add.items():
        df[col_nm] = label
    return df


def _by_column_name(api_info: dict, df: pd.DataFrame) -> pd.DataFrame:
    return pk.pk_by_col_nm(col_nm=api_info.get('pk_nm'), df=df)


def _multi_col_datetime(api_info: dict, df: pd.DataFrame) -> pd.DataFrame:
    return multi_col_date(
        api_info=api_info,
        df=df
    )


def _format(api_info: dict, df: pd.DataFrame) -> pd.DataFrame:
    """
    We rename the primary key to a common name to easily
    merge DataFrames later on.
    """
    common_pk_nm = pk.get_common_pk_nm(api_info.get(DTYPE),
                                       api_info.get(STYPE))
    df.index = df.index.rename(common_pk_nm)
    _type_index(api_info.get(DTYPE),
                api_info.get(STYPE),
                df,
                api_info.get(PK_FMT))
    return df


def _type_index(dtype, stype_str, df, pk_fmt):
    """
    Type-casts DataFrame index.
    """
    if dtype == dtyp.TIME_SERIES:
        dt_index = pd.to_datetime(df.index, format=pk_fmt)
        fmt = tfmt.get_date_fmt(styp.SType(stype_str))
        str_index = dt_index.strftime(fmt)
        df.index = pd.to_datetime(str_index)
    return df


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


def multi_col_date(api_info: dict, df: pd.DataFrame) -> pd.DataFrame:
    """
    Sets DataFrame index for Time Series DataSets where the index is spread
    over multiple columns.
    """
    pk_toks = api_info.get(PK_TOKENS)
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
    return df.drop([token[COL] for token in pk_toks], axis=COL_AXIS)


def _dt_str(df: pd.DataFrame, pk_toks: dict) -> str:
    """
    Extract a string column that will serve as the DataFrame's index.

    The tokens tell us where to find the date parts in the DataFrame.
    We return the column in the ISO standard format for datetimes.
    """
    date_parts = {}
    for pk_tok in pk_toks:
        for dp in date_parts(pk_tok):
            date_parts[dp] = extract_date_part(
                df, pk_tok[COL], pk_tok[FMT], dp
            )
    set_defaults(date_parts)
    return date_parts[Y] + '-' + date_parts[M] + '-' + date_parts[D]


def date_parts(pk_tok) -> list:
    """
    Return list of date parts in this pk token.
    """
    return [FMT_DATE_PART[fmt] for fmt in FMT_DATE_PART if fmt in pk_tok[FMT]]


def extract_date_part(df: pd.DataFrame, col_nm: str, fmt: str, date_part: str):
    """
    Extract date part from DataFrame.
    """
    return df[col_nm].apply(STRIP_FUNCS[date_part], args=(fmt))


def get_day_diff(from_day):
    return pd.to_timedelta(from_day, unit=PD_DAY)


STRIP_FUNCS = {
    Y: tfmt.stripyear,
    M: tfmt.stripmonth,
    D: tfmt.stripday
}


def set_defaults(date_parts: dict):
    """
    If a date part wasn't specified, use current datetime to set default.

    # todo: consider if using "now" for months, days, etc is appropriate
    """
    if Y not in date_parts:
        date_parts[Y] = str(datetime.today().year)


TEST_START_DATE = '2020-01-01'
TEST_DFR_LEN = 2
TEST_COL_NM = 'a'

TEST_DATE_INDEX = DateIndex(start=TEST_START_DATE, periods=TEST_DFR_LEN,
                            freq=styp.MONTHLY, name=dtyp.DATE)

TEST_PD_DF = pd.DataFrame(columns=[TEST_COL_NM],
                          data=[1, 2],
                          index=deepcopy(TEST_DATE_INDEX).get_index())

TEST_DFR_VAL1 = 1
TEST_DFR_VAL2 = 2
TEST_LAST_VAL = TEST_DFR_VAL2
TEST_DFR = DataFrame(cols=[TEST_COL_NM],
                     data=[TEST_DFR_VAL1, TEST_DFR_VAL2],
                     index=deepcopy(TEST_DATE_INDEX))
