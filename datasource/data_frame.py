"""
Starting to encapsulate Pandas DataFrames in this module.
Down the road, this module should be the "thingie" that holds
a DataSet's data, and the underlying representation (e.g., a
pandas DataFrame) should be hidden from all the rest of the code.
"""

import random
from copy import deepcopy
import json
import numpy as np
import pandas as pd

import common.time_fmts as tfmt

from data.apis import API_ID
import data.freq as frq

import datasource.col as col
import datasource.date_index as di
import datasource.data_series as dsrs
import datasource.discover_key as dkey
import datasource.dtype as dtyp
import datasource.missing_data as md
from datasource.multi_col_date import MULTI_COL_DATE_PARTS
import datasource.multi_col_date as mcd
import datasource.primary_key as pk
import datasource.sort_order as sord


# Pandas constants:
IDX_AXIS = 0
COL_AXIS = 1
FLOAT64 = col.FLOAT64
INT64 = col.INT64
PANDAS_INT64 = col.PANDAS_INT64
VALID_LABELS = ['right', 'left']
VALID_CLOSED = VALID_LABELS
CSV_HDR_DEFAULT = 'infer'
MAKE_NAN = 'coerce'
OUTER_JOIN = 'outer'
PANDAS_TABLE_ORIENT_DATA = 'data'
INCLUDE_ROW_NAMES = True

# constants dealing with keys:
KEY_TYPE = pk.KEY_TYPE
DISCOVER = pk.DISCOVER
BY_COL_NM = pk.BY_COL_NM
MULTI_COL_DATE = pk.MULTI_COL_DATE
NO_OP = pk.NO_OP
DEF_KEY_TYPE = pk.DEF_KEY_TYPE
PK_FMT = 'pk_fmt'

DTYPE = dtyp.DTYPE
STYPE = frq.STYPE

STATS_SEP = '\t'


DEF_DF_JSON_ORIENT = 'index'
# Write constants for the rest of these as needed:
VALID_ORIENTS = ['split', 'records', DEF_DF_JSON_ORIENT,
                 'columns', 'values', 'table']


ROW_WISE_RESULT_COL_NM = 'row-wise-result'

# some nonsense pandas sticks at the beginning of some stats:
CHARS_TO_TRIM = '\t0\n'


def sample_valid_close():
    return random.choice(VALID_CLOSED)


def is_valid_close(close):
    return close in VALID_CLOSED


def is_valid_orient(orient):
    return orient in VALID_ORIENTS


def clean_csv(csv_data: str):
    """
    Some of the pandas stats functions put nonsense at the start:
    eliminate it.
    """
    return csv_data[len(CHARS_TO_TRIM):]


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
        # some data frames may not have an index yet!
        if index_col:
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
            # we could get passed a pd.DataFrame OR a pd.Series
            if not isinstance(pd_df, pd.DataFrame):
                if not isinstance(pd_df, pd.core.series.Series):
                    raise ValueError('Bad type for DataFrame pd_df: '
                                     + f'{type(pd_df)=}')
            self.pd_df = pd_df
        else:
            pd_index = None
            if index is not None:
                self.dindex = index
                pd_index = index.get_pd_index()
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
        return dsrs.DataSeries(series=self.pd_df[col_nm])

    def __setitem__(self, col_nm, new_val):
        if not isinstance(new_val, dsrs.DataSeries):
            raise TypeError(f'Bad setitem in DataFrame: {new_val=}')
        self.pd_df[col_nm] = new_val.get_pd_series()

    def copy(self):
        return DataFrame(pd_df=self.pd_df.copy())

    def get_col_index(self, col_nm):
        return self.pd_df.columns.get_loc(col_nm)

    def iterrows(self):
        # TODO: We should hide Pandas knowledge here.
        return self.pd_df.iterrows()

    def select_rows(self, cond):
        """
        Alters this DataFrame to contain only data rows meeting cond.
        """
        self.pd_df.query(cond, inplace=True)

    def fill_missing_data(self, method):
        if method == md.ZERO:
            self.pd_df.fillna(value=0.0, inplace=True)
        elif method == md.PREV:
            self.pd_df.fillna(method='ffill', inplace=True)
        elif method == md.NEXT:
            self.pd_df.fillna(method='bfill', inplace=True)
        elif method == md.REMOVE:
            self.pd_df.dropna(inplace=True)
        elif method == md.LEAVE:
            # just leave the data as-is!
            pass

    def filter_start(self, start):
        """
        Filter out rows where index < start.
        """
        self.pd_df = self.pd_df[self.pd_df.index >= start]

    def rename_col(self, old_nm, new_nm):
        self.pd_df.rename(columns={old_nm: new_nm}, inplace=True)

    def _adj_fmt(self, fmt_str):
        def _col_formatter(cell):
            if cell is None or np.isnan(cell) or cell == '':
                print('in NaN branch')
                return ''
            else:
                return fmt_str.format(cell)
        return _col_formatter

    def format_col(self, col_nm, fmt):
        print('in format col')
        fmt_str = '{:,' + fmt + '}'
        self.pd_df[col_nm] = self.pd_df[col_nm].map(self._adj_fmt(fmt_str))

    def reduce_to_1_col(self, name):
        self.pd_df = self.pd_df[[name]]

    def drop_row(self, index):
        self.pd_df.drop(index, inplace=True)

    def drop_cols(self, col_list):
        """
        Remove specified columns from the DataFrame.
        """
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
        jsons the data itself.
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

    def is_index_datetime(self):
        return isinstance(self.pd_df.index, pd.DatetimeIndex)

    def get_val(self, col_nm, row_idx):
        return self.pd_df[col_nm][row_idx]

    def get_first_date(self):
        return tfmt.np_dt_to_str(self.get_first_np_date())

    def get_last_date(self):
        return tfmt.np_dt_to_str(self.get_last_np_date())

    def is_date_in_index(self, date: str) -> bool:
        pd_date = pd.to_datetime(date)
        return pd_date in self.pd_df.index

    def get_first_np_date(self):
        return self.pd_df.index.values[0]

    def get_last_np_date(self):
        return self.pd_df.index.values[-1]

    def make_col_numeric(self, col_nm, errors=MAKE_NAN):
        col = self.pd_df[col_nm]
        self.pd_df[col_nm] = pd.to_numeric(col, errors=errors)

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
        return stats.to_csv(sep=STATS_SEP, index=INCLUDE_ROW_NAMES)

    def calc_corrs(self):
        corr_df = self.pd_df.corr()
        return corr_df.to_csv(sep=STATS_SEP, index=INCLUDE_ROW_NAMES)

    def calc_var(self):
        """
        The whole "dirty" / "clean" CSV business is because some pandas
        functions need their csv cleaned up.
        """
        var_df = self.pd_df.var()
        dirty_csv = var_df.to_csv(sep=STATS_SEP, index=INCLUDE_ROW_NAMES)
        clean = clean_csv(dirty_csv)
        return "Data\tVariance\n" + clean

    def calc_skew(self):
        skew_df = self.pd_df.skew()
        clean = clean_csv(skew_df.to_csv(sep=STATS_SEP,
                                         index=INCLUDE_ROW_NAMES))
        return "Data\tSkew\n" + clean

    def calc_kurt(self):
        kurt_df = self.pd_df.kurt()
        clean = clean_csv(kurt_df.to_csv(sep=STATS_SEP,
                                         index=INCLUDE_ROW_NAMES))
        return "Data\tKurtosis\n" + clean

    def format_dates(self, fmt):
        self.pd_df.index = self.pd_df.index.strftime(fmt)

    def floor_month(self):
        self.pd_df.index = di.floor_month(self.pd_df.index)

    def floor_quarter(self):
        self.pd_df.index = di.floor_quarter(self.pd_df.index)

    def floor_year(self):
        self.pd_df.index = di.floor_year(self.pd_df.index)

    def create_prim_key(self, api_info):
        key_type = api_info.get(KEY_TYPE, DEF_KEY_TYPE)
        if key_type == NO_OP:
            return
        if key_type == DISCOVER:
            self.pd_df = dkey.discover(api_info, self.pd_df)
        elif key_type == BY_COL_NM:
            self.get_key_by_col_nm(api_info)
        elif key_type == MULTI_COL_DATE:
            date_parts = api_info.get(MULTI_COL_DATE_PARTS)
            if not date_parts:
                raise ValueError(f'{MULTI_COL_DATE_PARTS=} missing for '
                                 + f'{api_info[API_ID]=}')
            self.multi_col_date_key(date_parts)
        self.pd_df = get_common_key_name(api_info, self.pd_df)
        self.pd_df.sort_index(inplace=True)

    def set_date_range(self, start_date, end_date):
        """
        This method of doing this is deprecated!
        Must find new method.
        """
        self.pd_df = self.pd_df.loc[start_date:end_date]

    def get_key_by_col_nm(self, api_info: dict):
        return pk.pk_by_col_nm(col_nm=api_info.get('pk_nm'), df=self.pd_df)

    def multi_col_date_key(self, date_parts: dict) -> pd.DataFrame:
        """
        Sets DataFrame index for Time Series DataSets where the index is spread
        over multiple columns.
        """
        df_json_str = self.pd_df.to_json(orient='records')
        df_json = json.loads(df_json_str)
        mcol_date = mcd.MultiColDate.from_json(date_parts)
        new_dates = []
        for record in df_json:
            # 2. normalize the date parts in each row
            # 3. turn those parts into a single date
            new_date = mcol_date.cols_to_pd_date(mcol_date.norm_cols(record))
            new_dates.append(new_date)
        # 4. store that new date list in DATE
        self.pd_df.insert(0, di.DEF_DATE_INDEX_NM, new_dates)
        # 5. turn the new date into an index
        self.pd_df.set_index(di.DEF_DATE_INDEX_NM, inplace=True)
        # 6. drop the old date columns:
        self.drop_cols(mcol_date.get_col_names())

    def apply_func_row_wise(self, func, col_nms):
        result_data = [
            func(*self._select_row_entries_by_col_nms(row, col_nms))
            for _, row in self.iterrows()
        ]
        self[ROW_WISE_RESULT_COL_NM] = dsrs.DataSeries(pd.Series(
            name=ROW_WISE_RESULT_COL_NM,
            data=result_data,
            index=self.pd_df.index
        ))

    def _select_row_entries_by_col_nms(self, row, col_nms):
        col_idxs = [self.get_col_index(col_nm) for col_nm in col_nms]
        return row[col_idxs]


def is_null(thing):
    return pd.isnull(thing)


def infer_freq(df) -> frq.Freq:
    freq_str = pd.infer_freq(df.get_index())
    return frq.Freq(freq_str)


def concat(objs, axis=IDX_AXIS, ignore_index=False):
    """
    This typecasting should go away once we have fully encapsulated pandas!
    Also, this function is very awkward as it operates at different pandas
    levels, DataFrame and DataSeries, so doesn't have a "correct" home.
    """
    pd_objs = objs
    if isinstance(objs[0], DataFrame):  # We assume all objs are the same type!
        pd_objs = []
        for dframe in objs:
            pd_objs.append(dframe.pd_df)
    elif isinstance(objs[0], dsrs.DataSeries):
        pd_objs = []
        for dseries in objs:
            pd_objs.append(dseries.get_pd_series())
    return DataFrame(pd_df=pd.concat(pd_objs,
                                     axis=axis,
                                     ignore_index=ignore_index))


def l2s_div(dseries: dsrs.DataSeries, new_freq: str, old_freq,
            origin: str, rolling=True):
    """
    Evenly divides the longer period's values into the smaller period's.
    fwd_fill() is called to fill in the rows with the longer periods value,
    which is then divided by a conversion factor. This is a kind of messed up
    way to do this, and we should find a better one.
    """
    dseries = dsrs.fwd_fill(dseries, new_freq, old_freq, origin, rolling)
    return concat(
        [dsrs.div_completed(dseries, new_freq, old_freq),
         dsrs.div_partial(dseries, new_freq, old_freq)]
    )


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
                df[col_name].typecast(FLOAT64)
            df[col_name].typecast(coltype)


def merge_dframes(left, right, on, how=OUTER_JOIN):
    """
    Why is the default `how` `OUTER_JOIN`?
    """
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


def get_common_key_name(api_info: dict, df: pd.DataFrame) -> pd.DataFrame:
    """
    We rename the primary key to a common name to easily
    merge DataFrames later on.
    """
    pk_nm = pk.get_default_pk_nm(freq=api_info.get(STYPE))
    df.index = df.index.rename(pk_nm)
    _type_index(api_info.get(DTYPE),
                api_info.get(STYPE),
                df,
                api_info.get(PK_FMT))
    return df


def _type_index(dtype, freq_str, df, pk_fmt):
    """
    Type-casts DataFrame index.
    """
    if dtype == dtyp.TIME_SERIES:
        dt_index = pd.to_datetime(df.index, format=pk_fmt)
        fmt = tfmt.get_date_fmt(frq.Freq(freq_str))
        str_index = dt_index.strftime(fmt)
        df.index = pd.to_datetime(str_index)
    return df


YEAR = 'year'
MONTH = 'month'
DAY = 'day'

TEST_DSERS = dsrs.TEST_DSERS

TEST_START_DATE = di.TEST_START_DATE
TEST_DFR_LEN = di.TEST_DFR_LEN
TEST_COL_NM = dsrs.TEST_COL_NM
TEST_COL_NM2 = 'b'

TEST_DATE_INDEX = di.TEST_DATE_INDEX

TEST_DFR_VAL1 = 1
TEST_DFR_VAL2 = 2

TEST_PD_DF = pd.DataFrame(columns=[TEST_COL_NM],
                          data=[TEST_DFR_VAL1, TEST_DFR_VAL2],
                          index=deepcopy(TEST_DATE_INDEX).get_pd_index())

TEST_LAST_VAL = TEST_DFR_VAL2
TEST_DFR = DataFrame(cols=[TEST_COL_NM],
                     data=[TEST_DFR_VAL1, TEST_DFR_VAL2],
                     index=deepcopy(TEST_DATE_INDEX))


# We return this from an empty AQL program:
EMPTY_DATA_FRAME = DataFrame()


def make_test_dframe(cols, data):
    """
    Handy method for creating a DataFrame for tests.

    cols : List[str]
        A list of column names. Should match the number of columns in the data.
    data : List[List[str]]
        A list of lists. Each sub-list represents a row in the result
        DataSet.
    """
    assert isinstance(cols, list)
    assert isinstance(data, list)
    assert len(cols) == len(data[0])
    return DataFrame(cols=cols, data=data)
