"""
Copyright 2020-2021 API MixMaster LLC. All rights reserved.
This file has the DataSet class and its auxilliaries.
This is our fundamental class for representing the data
we get from an API, as well as the new data sets we
get from combining APIs.
"""
from copy import deepcopy
import json
import functools
import pathlib
from typing import List

import numpy as np
import typing

from common.api_consts import (
    API_KEY_FLD,
    DTYPE,
    PARAMS,
    SOURCE,
    STYPE,
    DATA_COL,
    LEGACY,
    DATA_COL_LEGACY,
    DOMAIN,
    NAME,
)
import common.time_fmts as tfmt

import data.domain as dom
import data.freq as frq
from datasource.col import Col
import datasource.col as col
from datasource.colset import ColSet
import datasource.data_frame as dfr
import datasource.date_index as di
import datasource.dtype as dtyp
import datasource.data_series as dsrs
import datasource.data_source as dsrc
import datasource.parse_resp as prsp
import datasource.primary_key as pk
import datasource.url_loader as uldr

import datasource.sort_order as sord

# the next two will be filled in later:
FLOOR_METHODS = None
L2S_METHODS = None
S2L_METHODS = None

SIMPLE = 'simple'
METHOD = 'method'

# DataSet fields
POSTAL_CODE = 'postal code'
DESCR = 'descr'
TAG = 'tag'
API_RESP_HDRS = 'api_resp_hdrs'
OUR_HDRS = 'our_hdrs'
COLS = 'cols'
DATA = 'data'
STATS = 'stats'
CORRS = 'corrs'
VAR = 'var'
SKEW = 'skew'
KURT = 'kurt'
MIN_CORR_COLS = 2  # at least two data cols needed for correlation!
STATS_SEP = dfr.STATS_SEP

# API Fields
API_COLS = 'cols'
API_RENAME = 'rename'
COL_DOMAIN = 'col_domain'
DROP = 'drop'

ORDER = 'order'
DEF_DS_NAME = 'Data Set'
DEF_DS_DESCR = 'Default Data Set'
IDX_COL_POSITION = 0

DEF_ORIGIN = 'start_day'

ADD_COLS = 'add_cols'

TEST_COL_NM = prsp.TEST_COL_NM

DEC_PLACES = 3


def str_to_num(val):
    ret = None
    if isinstance(val, str):
        try:  # maybe we have a string that just converts to an int...
            ret = int(val)
        except Exception:
            try:
                ret = round(float(val), DEC_PLACES)
            except Exception:
                pass
    return ret


def fmt_val_for_json(val):
    """
    Perhaps this is a comprehensive list of conversions we need,
    but I am not convinced: GC
    """
    converted = False
    ret = str_to_num(val)
    if ret is None:
        if isinstance(val, np.int64):
            ret = int(val)
            converted = True
        elif np.isnan(val):
            ret = None
            converted = True
        elif isinstance(val, np.float64):
            ret = round(float(val), DEC_PLACES)
            converted = True
    if not converted:
        ret = str(val)
    return ret


class DataSet(object):
    """
    This class represents a distinct collection of data.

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
    data: a dataframe (cutting over from pandas to our own)
    dtype: str
        The series type: validator at `dtype` module.
    freq: freq.Freq
        The sub-type. Use freq.get_valid_freqs() to see what you can
        construct this with.
    our_hdrs: dict
        The API request headers (if the DataSet was made from an API response).
    api_resp_hdrs: dict
        The API response headers (if the DataSet was made from an API
        response).
    order: str
        The intended sort order.
    """
    def __init__(self,  # noqa CFQ002
                 name: str,
                 df,
                 freq,
                 descr: str = '',
                 tag: str = '',
                 dtype: str = dtyp.TIME_SERIES,
                 our_hdrs: dict = None,
                 api_resp_hdrs: dict = None,
                 cols=None,
                 orientation: str = prsp.DEF_ORIENTATION,
                 order: str = sord.get_default()):
        self.name = name
        self.qry_str = {}
        self.descr = descr
        self.tag = tag
        # This isinstance should go away soon!
        if cols is None or isinstance(cols, list):
            self.cols = ColSet(cols)
        elif isinstance(cols, ColSet):
            self.cols = cols
        else:
            raise TypeError(f'Bad type for DataSet cols: {type(cols)=}')
        if not dtyp.is_valid_dtype(dtype):
            raise ValueError(f'Bad value for dtype: {dtype=}')
        self.dtype = dtype
        # This ridiculous bit of freq instancing should go away soon!
        self.freq = None
        if isinstance(freq, str):
            self.freq = frq.Freq(freq)
        elif isinstance(freq, frq.Freq):
            self.freq = freq
        else:
            raise TypeError(f'Invalid freq: {type(freq)}')
        self.our_hdrs = our_hdrs
        self.api_resp_hdrs = api_resp_hdrs
        self.orientation = orientation
        self.order = order
        self.dframe = None
        if not isinstance(df, dfr.DataFrame):
            raise TypeError(f'Bad data frame init type: {type(df)}')
        self.dframe = df
        self.dframe.sort(self.order)
        self.stats = None
        self.corrs = None
        self.var = None
        self.skew = None
        self.kurt = None

    def __contains__(self, col_nm):
        """
        Does this DataSet contain a column named col_nm?
        """
        return self.cols.get_col_by_nm(col_nm) is not None

    def __len__(self):
        """
        Returns the number of rows in the data.
        Running data and dframe in parallel!
        """
        return len(self.dframe)

    def __str__(self):
        data = str(self.dframe)
        return "\n".join([
            f'name = {self.name}',
            f'descr = {self.descr}',
            f'tag = {self.tag}',
            f'cols = {self.cols}',
            f'data = {data}',
            f'stats = {self.stats}',
            f'corrs = {self.corrs}',
            f'orientation = {self.orientation}',
            f'dtype = {self.dtype}',
            f'freq = {self.freq}',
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
        if not self.dframe == other.dframe:
            return False
        ret = True
        ret = ret and self.name == other.name
        ret = ret and set(self.cols) == set(other.cols)
        ret = ret and self.dtype == other.dtype
        ret = ret and self.freq == other.freq
        ret = ret and self.orientation == other.orientation
        ret = ret and self.order == other.order
        return ret

    def set_qry_str(self, qry_str: str):
        """
        What query parameters created this data set?
        """
        self.qry_str = qry_str

    def set_index(self, new_index: str):
        return self.dframe.set_index(new_index)

    def is_time_series(self):
        return self.dtype == dtyp.TIME_SERIES

    def get_col_by_nm(self, nm: str):
        """
        Gets a column by name.
        """
        return self.cols.get_col_by_nm(nm)

    def set_dom_for_col(self, col_nm, domain):
        col = self.get_col_by_nm(col_nm)
        col.set_domain(domain)

    def get_col_names(self):
        return self.cols.get_col_names()

    def get_freq(self):
        return self.freq

    def get_index(self):
        return self.dframe.get_index()

    def get_stats(self):
        return self.stats

    def get_corrs(self):
        return self.corrs

    def get_var(self):
        return self.var

    def get_skew(self):
        return self.skew

    def get_kurt(self):
        return self.kurt

    def get_val(self, col_nm, row_idx):
        return self.dframe.get_val(col_nm, row_idx)

    def to_json(self) -> dict:
        """
        Returns
        -------
        dict
            The DataSet as a jsonifiable dict.
            The data will be a list to preserve sort order.
        """
        cols = self.cols.to_json(True, self.freq)
        data = [self._sorted_row(index, row, cols) for index, row in
                self.iterrows()]
        return {
            NAME: self.name,
            PARAMS: self.qry_str,
            DESCR: self.descr,
            TAG: self.tag,
            DTYPE: self.dtype,
            STYPE: self.freq.to_json(),
            OUR_HDRS: self.our_hdrs,
            API_RESP_HDRS: self.api_resp_hdrs,
            COLS: cols,
            DATA: data,
            STATS: self.stats,
            CORRS: self.corrs,
            VAR: self.var,
            SKEW: self.skew,
            KURT: self.kurt,
            prsp.ORIENTATION: self.orientation,
            ORDER: self.order
        }

    def _sorted_row(self, index, row, cols_json):
        return self._sorted_row_index(index) \
               + self._sorted_row_values(row, cols_json)

    # The next few functions should be moved into data_frame.
    def _sorted_row_index(self, index) -> List:
        index_str = tfmt.fmt_dt(
            index.to_pydatetime(),
            tfmt.get_date_fmt(self.freq)
        )
        return [index_str]

    def _sorted_row_values(self, row, cols_json) -> List:
        return [fmt_val_for_json(row[colmn[NAME]])
                for colmn in cols_json[IDX_COL_POSITION + 1:]]

    def set_date_range(self, start_date, end_date):
        self.dframe.set_date_range(start_date, end_date)

    def get_start_date(self):
        return self.dframe.get_start_date()

    def get_end_date(self):
        return self.dframe.get_end_date()

    def get_sort_order(self):
        return self.order

    def set_sort_order(self, order):
        self.order = order
        self.sort(order)

    def prep_for_delivery(self):
        """
        The intention here is to have a method that does any last
        moment preparation before the DataSet is "sent off" to a
        client. Right now, that means getting the stats.
        """
        self.calc_stats()
        self.calc_corrs()
        self.calc_var()
        self.calc_skew()
        self.calc_kurt()

    def calc_stats(self):
        """
        Calculate some common stats for the DataSet.
        Use pandas default set for now.
        They get returned as a DataFrame;
        we turn them into a delimited string.
        """
        self.stats = self.dframe.calc_stats()

    def calc_var(self):
        """
        Calculate the var for the DataSet.
        """
        self.var = self.dframe.calc_var()

    def calc_skew(self):
        """
        Calculate the skew for the DataSet.
        """
        self.skew = self.dframe.calc_skew()

    def calc_kurt(self):
        """
        Calculate the kurtosis for the DataSet.
        """
        self.kurt = self.dframe.calc_kurt()

    def calc_corrs(self):
        """
        Calculate correlations for a data ser.
        Only do this if we have at least two data cols!
        They get returned as a DataFrame;
        we'll turn them into a tab-delimited string.
        """
        self.corrs = ''
        if len(self.cols) >= MIN_CORR_COLS:
            self.corrs = self.dframe.calc_corrs()

    def get_first_date(self):
        """
        Gets the first date in the data set as a string.
        """
        return self.dframe.get_first_date()

    def get_last_date(self):
        """
        Gets the last date in the data set as a string.
        """
        return self.dframe.get_last_date()

    def is_date_in_index(self, date: str) -> bool:
        return self.dframe.is_date_in_index(date)

    def to_csv(self) -> str:
        """
        Returns
        -------
        str
            Returns our DataSet's data as a csv-formatted string.
        """
        if self.is_time_series():
            date_format = tfmt.get_date_fmt(self.freq)
            self.dframe.format_dates(date_format)
        return self.dframe.to_csv()

    def iterrows(self):
        return self.dframe.iterrows()

    def get_name(self) -> str:
        """
        Return's the DataSet's name.
        """
        return self.name

    def get_title(self) -> str:
        """
        For the moment, a DataSet's title and its name are conflated!
        """
        return self.get_name()

    def get_tag(self) -> str:
        return self.tag if self.tag else self.name

    def get_data(self):
        return self.dframe

    def get_series_type(self):
        """
        Time series, geographical, etc.
        """
        return self.dtype

    def set_name(self, new_name):
        self.name = new_name

    def select_rows(self, cond):
        """
        Alters this DataSet to contain only data rows meeting cond.
        """
        self.dframe.select_rows(cond)

    def select_col(self, name):
        """
        This reduces a data_set to one column.
        Should be renamed.
        """
        self.cols = ColSet([colmn for colmn in self.cols if colmn.get_name() ==
                            name])
        self.dframe.reduce_to_1_col(name)

    def rename_col(self, old_nm, new_nm):
        colmn = self.get_col_by_nm(old_nm)
        if colmn is None:
            raise IndexError(f'In rename_col {old_nm} not found.')
        colmn.set_name(new_nm)
        self.dframe.rename_col(old_nm, new_nm)

    def format_col(self, col_nm, fmt):
        self.dframe.format_col(col_nm, fmt)

    def shift_dates(self, period: str):
        """
        Shifts the data sets dates by the given period.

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
        self.dframe.shift_dates(period)

    def shift_align_origin(self, origin):
        """
        Shifts a DataSet's index to align with the given origin.

        For example, we're given a weekly DataSet occurring on Tuesdays. If
        "origin" is a date on a "Wednesday", we add one day to each index
        value.

        We should NEVER see a comment like this in our code:
        *** NOT PRODUCTION READY ***
        *** Currently works only for weekly datasets. ***
        Code is either "production ready," or it never makes it to GitHub.
        """
        if tfmt.is_weekly(self.freq.get_unit(), self.freq.get_freq()):
            freq = tfmt.weekday_diff(origin, self.get_last_date())
            shift = f'{freq}{tfmt.DAY}'  # so we get, e.g., '4D'
            self.shift_dates(shift)

    def copy(self):
        return DataSet(
            name=self.name,
            descr=self.descr,
            tag=self.tag,
            dtype=self.dtype,
            freq=self.freq,
            our_hdrs=self.our_hdrs,
            api_resp_hdrs=self.api_resp_hdrs,
            cols=self.cols.copy(),
            df=self.dframe.copy()
        )

    def filter_start(self, start):
        """
        Filter DataSet's rows where index >= start.
        We must return self to use this as a filter!
        """
        assert start is not None
        self.dframe.filter_start(start)
        return self

    def fill_missing_data(self, method):
        self.dframe.fill_missing_data(method)

    def orient(self, orientation: str):
        """
        Orient the DataSet.
        """
        self.orientation = orientation

    def sort(self, order: str):
        """
        Sort this DataSet.
        """
        self.dframe.sort(order)
        self.order = order

    def is_sorted(self, order=sord.get_default()):
        """
        Returns True if `self` is sorted in `order`.
        False otherwise.
        """
        return self.order == order

    def retype_col(self, new_type, col_nm=None):
        """
        When we get the cols in from an API call, they may not have
        the correct type. For instance, numbers may come in like
        "64.6". Thus this method.
        We sometimes break the DataSet into single columns... then we don't
        need the col_nm!
        For now, unfortunately, we need to pass our dframe down to make this
        work!
        """
        self.cols.retype_col(new_type, self.dframe, col_nm=col_nm)

    def retype_cols(self):
        """
        A little kludgy, but we retype to cols own type to get make numeric
        working. We need to pass a dframe to make it work for now!
        """
        for col_nm in self.dframe:
            colmn = self.get_col_by_nm(col_nm)
            colmn.retype(colmn.get_type(), self.dframe)

    def _l2s_col(self, col_nm: str,
                 freq_str: str, func=None, origin=None,
                 rolling=True):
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
        freq_str: str
            the desired frequency
        """
        col = self.get_col_by_nm(col_nm)
        series = self.dframe[col_nm]
        if func is None:
            func = L2S_METHODS[col.get_domain()]
        return func(series, freq_str, self.freq, origin, rolling)

    def longer_time_to_shorter(
            self,
            freq_str: str,
            func=None,
            origin=None,
            rolling=True
    ):
        """
        Breakout data to fit a shorter time frame.
        """
        self.dframe = dfr.concat([
            self._l2s_col(
                col_nm,
                freq_str,
                func,
                origin,
                rolling
            )
            for col_nm in self.dframe
        ], axis=dfr.COL_AXIS)
        self.freq = frq.Freq(freq_str)

    def _s2l_col(self,  # noqa CFQ002
                 col_nm: str,
                 freq: str,
                 func: str = None,
                 origin: str = DEF_ORIGIN,
                 label: str = None,
                 closed: str = None):
        """
        Convert column from a shorter to a longer period column.
        I don't have any idea what this nonsense is with try and except
        stuff, but I aim to find out!
        """
        col = self.get_col_by_nm(col_nm)
        series = self.dframe[col_nm]
        if not func:
            func = S2L_METHODS[col.get_domain()]
        try:
            series.typecast(dfr.FLOAT64)
            col.set_type(dfr.FLOAT64)
        except ValueError:
            resampler = series.resample(freq, origin=DEF_ORIGIN)
            func = dsrs.FIRST
        else:
            resampler = series.resample(freq, origin=origin,
                                        label=label, closed=closed)
        return series.aggregate(resampler, func)

    def _prepare_origin(self, origin: str):
        """
        In order to resample, the origin should be a datetime.

        Sometimes the client may pass a non-datetime origin, such as "Tuesday".
        Here we translate those kinds of inputs to datetimes.
        """
        freq = self.freq.get_freq()
        if tfmt.is_weekly(self.freq.get_unit(), freq) \
                and origin.lower() in tfmt.DOW_TO_ISO_CODE:
            fmt = tfmt.get_date_fmt(self.freq)
            first_date = self.dframe.format_origin(fmt)
            origin = tfmt.day_of_week_origin(weekday=origin,
                                             ref_date=first_date)
        return origin

    def shorter_time_to_longer(self,
                               freq_str: str,
                               func: str = None,
                               origin: str = DEF_ORIGIN,
                               label: str = None,
                               closed: str = None):
        """
        Combine data to fit a longer time frame.
        """
        if label is not None:
            assert label in dfr.VALID_LABELS
        if closed is not None:
            assert closed in dfr.VALID_CLOSED
        self.freq = frq.Freq(freq_str)
        origin = self._prepare_origin(origin)
        self.dframe = dfr.concat([self._s2l_col(col_nm, freq_str,
                                                func, origin,
                                                label, closed) for
                                  col_nm in self.dframe], axis=dfr.COL_AXIS)
        self.floor()

    def set_period(self, freq):
        if isinstance(freq, str):
            self.freq = frq.Freq(freq)
        elif isinstance(freq, frq.Freq):
            self.freq = freq
        else:
            raise TypeError(f'Invalid freq: {type(freq)}')

    def get_time_unit(self):
        return self.freq.get_unit()

    def get_time_freq(self):
        return self.freq.get_freq()

    def get_col_name(self, col_idx):
        return self.cols.get_col_name(col_idx)

    def is_col_all_null(self, col_idx):
        col_nm = self.get_col_name(col_idx)
        return self.dframe.is_col_all_null(col_nm)

    def _floor_month(self):
        """
        Adjust index dates back to the first of the month.
        """
        self.dframe.floor_month()

    def _floor_year(self):
        """
        Adjust index dates back to the first of the year.
        """
        self.dframe.floor_year()

    def _floor_quarter(self):
        """
        Adjust index dates back to first day of each quarter.
        """
        self.dframe.floor_quarter()

    def floor(self):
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
        if self.get_time_unit() in FLOOR_METHODS:
            func = FLOOR_METHODS[self.get_time_unit()]
            func(self)

    def adj_freq(self, new_freq: str, func: str = None,
                 origin: str = DEF_ORIGIN, label: str = None,
                 closed: str = None):
        diff = tfmt.freq_diff(self.get_time_unit(),
                              self.get_time_freq(),
                              frq.get_unit(new_freq),
                              frq.get_freq(new_freq))
        if diff < 0:
            # customers requested more features for s2l
            self.shorter_time_to_longer(new_freq, func, origin, label, closed)
        elif diff > 0:
            # than they have for l2s, thus fewer params here:
            self.longer_time_to_shorter(new_freq, func, origin)
        if tfmt.is_our_date_fmt(origin):
            # Why do we need to restrict this to one date format?
            self.shift_align_origin(origin)


def dset_from_raw_data(api_id, api_info, api_data):
    """
    Return a DataSet from a data source's data.
    Parameters
    ----------
    api_id
        The id of the api to be used.

    Returns
    -------
    DataSet
        Constructed from the API's configuration and API's data.
    """
    try:
        dframe = prsp.extract_df(api_id, api_info, api_data)
    except Exception as e:
        raise ValueError(f'Unable to extract dataframe for {api_id=};'
                         f'{str(e)}')
    try:
        if api_info.get(API_COLS):
            dframe.create_prim_key(api_info)
            if not api_info.get(LEGACY, {}).get(DATA_COL_LEGACY, True):
                new_drop_cols(api_info, dframe)
                col = get_single_col(api_info, dframe)
                rename_col(api_info, dframe, col)
                # Note: the single column is put into an array for now, in
                # order to accomodate the old format, but it should be updated
                cols = [col]
            else:
                drop_cols(api_info, dframe)
                cols = get_col_list(api_info, dframe)
                rename_cols(api_info, dframe, cols)
        else:
            raise ValueError(f'Cols missing in raw data for {api_id=}')
    except Exception as e:
        raise ValueError(f'Unable to format cols for {api_id=}; {str(e)}')
    dset = DataSet(api_info.get(NAME), dframe, api_info.get(STYPE),
                   descr=api_info.get(DESCR), tag=api_id,
                   dtype=api_info.get(DTYPE), our_hdrs=api_info.get('headers'),
                   cols=cols, orientation=api_info.get(prsp.ORIENTATION))
    dset.retype_cols()
    return dset


# sample data to test drop_cols():
DROP_TEST_DSRC_INFO = {
    API_COLS: {
        TEST_COL_NM: {
            DROP: True
        }
    }
}
COL_TO_DROP = TEST_COL_NM


def drop_cols(dsrc_info: dict, dframe: dfr.DataFrame):
    """
    Remove specified columns from the DataFrame.
    """
    dsrc_cols = dsrc_info.get(API_COLS, {})
    cols_to_drop = [
        col_nm for col_nm in dsrc_cols
        if dsrc_cols[col_nm].get(DROP, False)
    ]
    if cols_to_drop:
        dframe.drop_cols(cols_to_drop)


def new_drop_cols(dsrc_info: dict, dframe: dfr.DataFrame):
    """
    Removes all columns that are NOT specified in the datasource's
    data_col field.
    Note: We have to specifically avoid removing the pk_nm column
    """
    cols_to_drop = dframe.get_col_names()
    cols_to_drop.remove(dsrc_info[DATA_COL])
    # cols_to_drop.remove(dsrc_info[PK_NM])
    if cols_to_drop:
        dframe.drop_cols(cols_to_drop)


def _get_source(dsrc_info: dict):
    """
    This must be modified to work per col!
    """
    return dsrc_info.get(SOURCE, '')


def _get_cite(dsrc_info: dict):
    """
    This must be modified to work per col!
    """
    return dsrc_info.get(dsrc.CITE, '')


def _get_descr(dsrc_info: dict):
    """
    This must be modified to work per col!
    """
    return dsrc_info.get(dsrc.DESCR, '')


def _get_units(dsrc_info: dict):
    """
    This must be modified to work per col!
    """
    return dsrc_info.get(dsrc.UNITS, '')


def get_col_list(dsrc_info: dict, dframe: dfr.DataFrame):
    """
    This is only called for single data sources, not when they are being
    combined!
    The footnotes must be moved into the list comprehension!
    """
    footnotes = {
        dsrc.UNITS: _get_units(dsrc_info),
        SOURCE: _get_source(dsrc_info),
        dsrc.CITE: _get_cite(dsrc_info),
        col.LINK: uldr.build_full_url(dsrc_info, exclude=API_KEY_FLD),
        col.DATA_DESCR: _get_descr(dsrc_info),
    }
    dsrc_cols = dsrc_info.get(API_COLS, {})
    col_nms = dframe.get_col_names()
    cols = [
        Col(
            name=col_nm,
            domain=_get_domain(col_nm, dsrc_cols),
            col_type=_get_col_type(col_nm, dsrc_cols),
            footnotes=footnotes
        )
        for col_nm in col_nms
    ]
    return cols


def get_single_col(dsrc_info: dict, dframe: dfr.DataFrame):
    """
    Puts the data column into the correct format,
    note that the fact it is an array is a temporary holdover
    """
    footnotes = {
        dsrc.UNITS: _get_units(dsrc_info),
        SOURCE: _get_source(dsrc_info),
        dsrc.CITE: _get_cite(dsrc_info),
        col.LINK: uldr.build_full_url(dsrc_info, exclude=API_KEY_FLD),
        col.DATA_DESCR: _get_descr(dsrc_info),
    }
    col_nm = dsrc_info[DATA_COL]
    new_col = Col(
            name=col_nm,
            domain=_get_domain_new(dsrc_info),
            footnotes=footnotes
          )
    return new_col


def _get_col_type(col_nm, dsrc_cols):
    if col_nm in dsrc_cols:
        return dsrc_cols[col_nm].get(col.COL_TYPE, col.UNKNOWN)
    return col.UNKNOWN


def _get_domain(col_nm: str, dsrc_cols: dict):
    if col_nm in dsrc_cols:
        return dsrc_cols[col_nm].get(col.DOMAIN, dom.DEFAULT)
    return dom.DEFAULT


def _get_domain_new(dsrc_info: dict):
    return dsrc_info.get(DOMAIN, dom.DEFAULT)


# sample data to test rename_cols():
COL_NEW_NM = 'unlikely to be the old name'
RENAME_TEST_DSRC_INFO = {
    API_COLS: {
        TEST_COL_NM: {
            col.RENAME: COL_NEW_NM
        }
    }
}


def rename_cols(api: dict, dframe: dfr.DataFrame, cols: list):
    """
    Rename the report's columns.
    """
    api_cols = api.get(API_COLS)
    for colmn in cols:
        col_nm = colmn.get_name()
        if col_nm in api_cols:
            new_name = api_cols[col_nm].get(col.RENAME, False)
            if new_name:
                dframe.rename_col(col_nm, new_name)
            colmn.set_name(new_name)


def rename_col(api: dict, dframe: dfr.DataFrame, col: list):
    """
    Rename the dataframe's single column
    """
    col_nm = col.get_name()
    new_name = api.get(NAME)
    dframe.rename_col(col_nm, new_name)
    col.set_name(new_name)


def entry_is_null(entry):
    return dfr.is_null(entry)


# to make it east for other modules to create a DataSet for
# testing, we are going to build some scaffolding here:
TEST_START_DATE = '2020-01-01'
TEST_START_DATE_PLUS_3YEARS = '2023-01-01'
TEST_START_DATE_EOM = '2020-01-31'
TEST_DI_LAST_DATE = '2020-02-29'
TEST_START_DATE_PLUS_1DAY = '2020-01-02'
TEST_START_DATE_PLUS_1MON = '2020-02-01'
TEST_Q1_END_DATE = '2020-03-31'
TEST_Q2_START_DATE = '2020-04-01'
TEST_Q2_END_DATE = '2020-06-30'
TEST_START_DATE_MINUS_1Q = '2019-10-01'

TEST_COL2_NM = prsp.TEST_COL2_NM
TEST_RESP_JSON = prsp.TEST_RESP_JSON

TEST_DATA_LIST = [1, 2, 3]

TEST_DATE_INDEX = di.DateIndex(start=TEST_START_DATE,
                               periods=len(TEST_DATA_LIST),
                               freq=frq.ALT_MONTHLY,
                               name=pk.DEF_PK_NM)

TEST_DATE_INDEX_PLUS3 = di.DateIndex(start=TEST_START_DATE_PLUS_3YEARS,
                                     periods=len(TEST_DATA_LIST),
                                     freq=frq.ALT_MONTHLY,
                                     name=pk.DEF_PK_NM)

TEST_DS1_VAL1 = dfr.TEST_DFR_VAL1
TEST_DS1_VAL2 = dfr.TEST_DFR_VAL2
LAST_TEST_VAL = TEST_DS1_VAL2

# todo: these datasets have an end-of-month frequency
#   we typically work with beginning-of-month frequencies.
#   It's probably worth changing these test datasets so they fall
#   on the first days of their periods.
TEST_DS1_NM = "test dataset 1"
TEST_DS1_FREQ = frq.MONTHLY
TEST_DS1 = DataSet(TEST_DS1_NM, dfr.TEST_DFR, TEST_DS1_FREQ,
                   descr="test", order=sord.ASC,
                   cols=[Col(name=TEST_COL_NM,
                             col_type=dfr.FLOAT64,
                             footnotes=dict())])
# An empty AQL program will return this:
EMPTY_DS_NAME = 'Empty DataSet'
EMPTY_DATA_SET = DataSet(EMPTY_DS_NAME, dfr.EMPTY_DATA_FRAME, frq.MONTHLY)


def get_test_dset(dset: DataSet):
    """
    Does a deepcopy so one test doesn't f*(& up another one.
    """
    return deepcopy(dset)


TEST_DSET_NM = 'test dset'
TEST_DSET_DESCR = 'test dset descr'


# these refer to test_dset_w_nan:
ROWS_WO_NANS = 2
NAN_ROW = 1
NAN_TEST_VAL_PREV = dfr.TEST_DFR_VAL1
NAN_TEST_VAL_NEXT = dfr.TEST_DFR_VAL2


def test_dset_plus3():
    dframe = dfr.DataFrame(cols=[TEST_COL_NM],
                           data=[NAN_TEST_VAL_PREV, np.nan, NAN_TEST_VAL_NEXT],
                           index=deepcopy(TEST_DATE_INDEX_PLUS3))
    return DataSet('Test dset plus 3 years', dframe, frq.MONTHLY,
                   descr="test", order=sord.ASC,
                   cols=[Col(name=TEST_COL_NM,
                             col_type=dfr.FLOAT64,
                             footnotes={})])


def test_dset_w_nan():
    dframe = dfr.DataFrame(cols=[TEST_COL_NM],
                           data=[NAN_TEST_VAL_PREV, np.nan, NAN_TEST_VAL_NEXT],
                           index=deepcopy(TEST_DATE_INDEX))
    return DataSet('Test dset with NaN', dframe, frq.MONTHLY,
                   descr="test", order=sord.ASC,
                   cols=[Col(name=TEST_COL_NM,
                             col_type=dfr.FLOAT64,
                             footnotes={})])


def make_test_dset(  # noqa: CFQ002
    col_nms: List[str],
    data: List[List[str]],
    dindex: di.DateIndex = None,
    freq: typing.Union[str, frq.Freq] = frq.MONTHLY,
    order=sord.ASC,
    start_date=None,
    name=None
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
    freq: frq.Freq
        The result dset's frequency.
    order: from sort_order: the default has changed, so we need to
        set it here to the old default to pass tests.
    """
    if name is None:
        name = TEST_DSET_NM
    this_index = None
    if dindex is not None:
        this_index = dindex
    elif start_date is not None:
        this_index = di.DateIndex(start=start_date, periods=len(data),
                                  freq=str(freq))
    return DataSet(
        name,
        dfr.DataFrame(data=data, cols=col_nms, index=this_index),
        freq,
        descr=TEST_DSET_DESCR,
        cols=[Col(name=col_nm) for col_nm in col_nms],
        order=order,
    )


def from_csv_file(file_path: typing.Union[str, pathlib.Path]) -> DataSet:
    """
    Creates a DataSet from a CSV file.
    """
    df = dfr.DataFrame.from_csv(file_path, index_col=pk.DEF_PK_NM)
    return DataSet(
        name=str(file_path),
        descr=str(file_path),
        freq=dfr.infer_freq(df),
        df=df,
        cols=[
            Col(name=col_nm,
                col_type=col.UNKNOWN) for col_nm in df
        ]
    )


def join_rows(dss: List[DataSet], tags: List[str]) -> List[DataSet]:
    """
    Vertically joins any DataSet with a tag in the tags list. Other DataSets
    are returned unaffected.
    """
    rj_dss, dss = _split(dss, tags)
    rj_ds = concat(rj_dss)
    dss.append(rj_ds)
    return dss


def _split(dss: List[DataSet],
           tags: List[str]) -> (List[DataSet], List[DataSet]):
    """
    Takes a list of DataSets. Sorts them into two lists: the first
    list contains those with tags in the tags parameter.
    """
    return ([ds for ds in dss if ds.get_tag() in tags],
            [ds for ds in dss if ds.get_tag() not in tags])


def concat(dss: List[DataSet]) -> DataSet:
    """
    Vertically joins a list of DataSets.
    """
    df = dfr.concat([ds.get_data() for ds in dss], ignore_index=True)
    return DataSet(
        " + ".join(ds.name for ds in dss),
        df,
        dss[0].get_freq(),
        descr=" + ".join(ds.descr for ds in dss),
        cols=dss[0].cols,
    )


def is_same_freq(data_sets):
    first_freq = data_sets[0].get_freq()
    for dset in data_sets:
        if first_freq != dset.get_freq():
            return False
    return True


def validate_join(data_sets: List[DataSet]):
    """
    Validate that all the to-be-joined data sets have
    the same data type, freq, and a common index.
    """
    if not is_same_freq(data_sets):
        raise ValueError('Frequency mismatch.')
    if not exists_index_overlap(data_sets):
        raise NotImplementedError('These data sets have no date overlap.')


def join_data_sets(data_sets: List[DataSet]) -> DataSet:
    """
    Joins any number datasets of like dtype and freq.
    (We only have one dtype.)

    Parameters
    ----------
    data_sets : List[DataSet]
        One of the DataSets to be joined.

    Returns
    -------
    DataSet
        A new DataSet resulting from the join.
    """
    if len(data_sets) < 1:
        raise ValueError('No data sets to join.')
    elif len(data_sets) == 1:
        return data_sets[0]
    else:
        validate_join(data_sets)
        return functools.reduce(merge_dsets, data_sets)


def merge_dsets(ds1: DataSet,
                ds2: DataSet) -> DataSet:
    """
    Merge two DataSets.
    """
    join_key = pk.get_default_pk_nm(freq=ds2.freq)
    _disamb_col_names(ds1, ds2)
    dframe = dfr.merge_dframes(ds1.dframe, ds2.dframe, join_key)
    cols = ds1.cols + ds2.cols
    return DataSet(
        _get_merge_name(ds1, ds2),
        dframe,
        ds1.freq,
        descr='',  # no description for merged sets
        dtype=ds1.dtype,
        our_hdrs=None,
        api_resp_hdrs=None,
        cols=cols,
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
        if colmn.get_name() in ds2.dframe:
            repeat_nm = colmn.get_name()
            _gen_new_col_nm(ds1, repeat_nm)
            _gen_new_col_nm(ds2, repeat_nm)


def _gen_new_col_nm(ds: DataSet, old_nm: str):
    ds.rename_col(old_nm, old_nm + f" (from {ds.name})")


def _get_merge_name(ds1: DataSet, ds2: DataSet):
    if ds1.name != ds2.name:
        return f'{ds1.name} + {ds2.name}'
    return ds1.name


def exists_index_overlap(dsets: List[DataSet]) -> bool:
    indices = [dset.get_index() for dset in dsets]
    shared_idx = functools.reduce(
        lambda idx, other_idx: idx.intersection(other_idx), indices
    )
    return len(shared_idx) > 0


FLOOR_METHODS = {
    tfmt.MONTH: DataSet._floor_month,
    tfmt.YEAR: DataSet._floor_year,
    tfmt.QUARTER: DataSet._floor_quarter,
}

# maps domain types to the default method used to transform
# a dataset from a longer time to a shorter one.
L2S_METHODS = {
    dom.TOTAL: dfr.l2s_div,
    dom.CUMULATIVE: dsrs.linear_interp,
    dom.PCNT_CHANGE: dfr.l2s_div,
    dom.DEFAULT: dsrs.fwd_fill,
    dom.PERCENT: dsrs.fwd_fill,
    dom.PRICE: dsrs.fwd_fill,
    dom.INDEX: dsrs.fwd_fill,
    dom.AVERAGE: dsrs.fwd_fill,
    dom.RATING: dsrs.fwd_fill,
    dom.RANKING: dsrs.fwd_fill,
    dom.RATE: dsrs.fwd_fill,
    dom.RATIO: dsrs.fwd_fill,
    None: dsrs.fwd_fill
}


# maps domain types to the method used to transform
# a dataset from a shorter time to a longer one.
S2L_METHODS = {
    dom.TOTAL: dsrs.SUM,
    dom.CUMULATIVE: dsrs.LAST,
    dom.PCNT_CHANGE: dsrs.agg_pcnt_change,
    dom.DEFAULT: dsrs.MEAN,
    dom.PERCENT: dsrs.MEAN,
    dom.PRICE: dsrs.MEAN,
    dom.INDEX: dsrs.MEAN,
    dom.AVERAGE: dsrs.MEAN,
    dom.RATING: dsrs.MEAN,
    dom.RATE: dsrs.MEAN,
    dom.RATIO: dsrs.MEAN,
    None: dsrs.MEAN,
}


def new_ds(dset: DataSet):
    """
    Just in case we don't use deepcopy one day...
    """
    return deepcopy(dset)
