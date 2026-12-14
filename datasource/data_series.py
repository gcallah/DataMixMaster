import copy
import functools
import random

import warnings
warnings.simplefilter(action='ignore', category=FutureWarning)

import pandas as pd  # noqa E402

from common.api_consts import (  # noqa E402
    TIME_SERIES
)
import backendcore.common.time_fmts as tfmt  # noqa E402
import data.freq as frq  # noqa E402
import datasource.col as col  # noqa E402
import datasource.date_index as di  # noqa E402
import datasource.primary_key as pk  # noqa E402

REINDEX_METHOD = 'bfill'
REINDEX_LIMIT = 1

# Sampling functions:
LINEAR = 'linear'
MEAN = 'mean'
LAST = 'last'
FIRST = 'first'
SUM = 'sum'

DEF_ORIGIN = 'start_day'

FLOAT64 = col.FLOAT64

FWD_FILL = 'ffill'
BACK_FILL = 'backfill'

VALID_SAMPLING_FUNCS = [LINEAR, MEAN, LAST, FIRST, SUM]

NORMALIZED_YEAR_LEN = 4
NORMALIZED_MONTH_LEN = 2
NORMALIZED_DAY_LEN = 2

DONT_NEED_FLOOR = [frq.DAILY, frq.WEEKLY]


def is_valid_sampling_func(f):
    return f in VALID_SAMPLING_FUNCS


def sample_func():
    return random.choice(VALID_SAMPLING_FUNCS)


def get_by_label_or_pos(series: pd.Series, key):
    """
    Look up `key` in `series`: an int is a position unless the index holds
    ints, in which case it is a label; anything else is a label.
    (pandas used to guess this itself, but that is deprecated.)
    """
    is_int_key = isinstance(key, int) and not isinstance(key, bool)
    if is_int_key and not pd.api.types.is_integer_dtype(series.index):
        return series.iloc[key]
    return series[key]


class DataSeries():
    """
    Our wrapper around a pandas (for now) Series.
    This is pretty much BS: doesn't really wrap pd.Series
    at all, since it both takes one as input and emits them.
    Should just be turned into functions for dealing with pd.Series.
    """
    def __init__(self, series=None):
        if isinstance(series, pd.Series):
            self.series = series
        else:
            try:
                self.series = pd.Series(data=series)
                self.series.to_timestamp()
            except Exception:
                raise TypeError('Bad type for initing DataSeries: '
                                + f'{type(series)=}')

    def __eq__(self, other):
        return self.series.equals(other.series)

    def __getitem__(self, key):
        """
        An int key is a position unless the index itself holds ints;
        anything else (e.g. a date) is a label.
        """
        return get_by_label_or_pos(self.series, key)

    def __iter__(self):
        for x in self.series:
            yield x

    def __str__(self):
        return str(self.series)

    def __len__(self):
        return len(self.series)

    def typecast(self, new_type):
        if not col.is_valid_type(new_type):
            raise TypeError(f'Bad type for typecast: {type(new_type)=}')
        try:
            if isinstance(new_type, str):
                print('Found a str for astype.')
                # print_stack()
            self.series = self.series.astype(new_type)
        except Exception as e:
            print(f'Error type casting: {str(e)=}')
            raise e

    def get_type(self):
        return self.series.dtype

    def get_time_unit(self):
        freq = self.series.index.freqstr
        if freq.startswith('Y'):
            return tfmt.ANNUAL
        else:
            return self.series.index.freqstr[0]

    def get_values(self):
        return self.series.tolist()

    def get_index(self):
        return self.series.index

    def get_pd_series(self):
        """
        This should rarely be used!
        And should be eliminated over time.
        """
        return self.series

    def set_pd_series(self, pd_series):
        """
        This should rarely be used!
        And should be eliminated over time.
        """
        self.series = pd_series

    def resample(self, freq, origin=DEF_ORIGIN, label=None, closed=None):
        if not frq.is_valid_freq(freq):
            raise ValueError(f'Bad frequency in to_period: {freq=}')
        if isinstance(self.series.index, pd.DatetimeIndex):
            freq = frq.to_resample_offset(freq)
        return self.series.resample(freq, origin=origin, label=label,
                                    closed=closed)

    def fwd_fill(self, resampler):
        self.series = resampler.ffill()
        return self.series

    def aggregate(self, resampler, agg_func):
        self.series = resampler.agg(agg_func)
        return self.series

    def to_period(self, freq):
        if not frq.is_valid_freq(freq):
            raise ValueError(f'Bad frequency in to_period: {freq=}')
        self.series = self.series.to_period(freq)

    def to_dateindex(self):
        """
        Restore series to having a date index after we f'ed with it.
        """
        self.series.index = self.series.index.to_timestamp()

    def fill_missing(self, method=FWD_FILL):
        if method in (FWD_FILL, 'pad'):
            self.series = self.series.ffill()
        elif method in (BACK_FILL, 'bfill'):
            self.series = self.series.bfill()
        else:
            raise ValueError(f'Unknown fill method: {method=}')

    def apply_func(self, func):
        self.series = self.series.map(func)

    def is_unique(self):
        return self.series.is_unique

    def rolling_mean(self, window_sz):
        self.series = self.series.rolling(window_sz,
                                          min_periods=1,
                                          center=True).mean()

    def get_first_date(self):
        return self.series.index[0].to_pydatetime()

    def get_last_date(self):
        return self.series.index[-1].to_pydatetime().date()

    def reindex(self, new_freq: str, old_freq: frq.Freq):
        """
        Reindexes to the new freq.
        """
        end = self.get_last_date()
        approx_start = self.get_first_date()
        start = tfmt.beg_period(old_freq.get_unit(), old_freq.get_freq(),
                                approx_start)
        dt_range = di.DateIndex(start=start, end=end, freq=new_freq)
        dt_range.set_name(pk.get_default_pk_nm(TIME_SERIES, old_freq))
        self.series = self.series.reindex(dt_range.get_pd_index(),
                                          method=REINDEX_METHOD,
                                          limit=REINDEX_LIMIT)

    def floor(self, new_freq):
        self.series.index = di.floor(self.series.index, frq.Freq(new_freq))

    def linear_interp(self, new_freq: str, old_freq: frq.Freq,
                      origin: str = None, rolling=False):
        self.reindex(new_freq, old_freq)
        if new_freq not in DONT_NEED_FLOOR:
            self.floor(frq.Freq(new_freq))
        pd_series = self.series.interpolate(LINEAR, limit=tfmt.LONGEST_PERIOD)
        self.set_pd_series(pd_series)


"""
Some funcs involving data series.
Some of these perhaps should NOT be funcs, but methods.
Or at least the bulk of their code should be methods.
"""


def linear_interp(series: DataSeries, new_freq: str,
                  old_freq: frq.Freq, origin: str,
                  rolling=False) -> DataSeries:
    """
    Reindex the dates, find the new floor date for the time period,
    and then interpolate the data.
    NB: new_freq is a frequency string, while old_freq is a Frequency object.
    """
    series.linear_interp(new_freq, old_freq, rolling=rolling)
    return series


INITIAL_VAL = 1


def agg_pcnt_change(series: pd.Series):
    """
    Aggregates the net percent change over a time series.
    We do a minus one at the end since the new val answer will be something
    like 1.05, but we want just the .05.
    """
    new_val = functools.reduce(lambda x, y: x + x*y, series, INITIAL_VAL)
    return new_val - INITIAL_VAL


def get_conv_factor(new_freq: frq.Freq, old_freq: frq.Freq):
    return tfmt.period_conv_factor(
        old_unit=old_freq.get_unit(),
        old_freq=old_freq.get_freq(),
        new_unit=new_freq.get_unit(),
        new_freq=new_freq.get_freq()
    )


def div_completed(dseries: DataSeries, new_freq: str, old_freq: frq.Freq):
    """
    Here are the shorter periods have already been forwarded filled with the
    value for the longer period. Now we are going to divide them by the
    conversion factor to get the actual value.  For periods already completed,
    we don't have to worry about % completed.
    """
    conv_fact = get_conv_factor(frq.Freq(new_freq), old_freq)
    completed = tfmt.beg_period(old_freq.get_unit(), old_freq.get_freq())
    return dseries.series[dseries.series.index < str(completed)] * conv_fact


def div_partial(dseries: DataSeries, new_freq: str, old_freq: frq.Freq,
                curr_date=None):
    """
    If we are part-way through a period, evenly divide into shorter
    component periods up to "now."

    So for example, suppose "now" is August 9th, 2021, and we're
    transforming a 1Y time series to a 1M. We should not divide year's
    value into 12 equal portions. Rather, we should divide them into seven
    equal parts ending in July.
    """
    conv_factor = get_conv_factor(frq.Freq(new_freq), old_freq)
    portion = tfmt.portion_through_period(old_freq.get_unit(), curr_date)
    adj_conv_factor = conv_factor
    if portion != 0:
        adj_conv_factor = conv_factor / portion
    completed = tfmt.beg_period(old_freq.get_unit(), old_freq.get_freq(),
                                curr_date=curr_date)
    dseries.series = dseries.series[dseries.series.index < str(tfmt.now())]
    return (dseries.series[dseries.series.index >= str(completed)] *
            adj_conv_factor)


def fwd_fill(series: DataSeries, new_freq: str,
             old_freq, origin: str, rolling=True) -> DataSeries:
    old_freq_str = str(old_freq)
    # convert date index to period index:
    series.to_period(freq=old_freq_str)
    # because we need a period index to do this:
    resampler = series.resample(new_freq, origin=origin)
    series.fwd_fill(resampler)
    if rolling:
        window_sz = frq.get_rolling_window_sz(old_freq_str, new_freq)
        if window_sz:
            series.rolling_mean(window_sz)
    # convert period index back to date index in pandas:
    series.to_dateindex()
    return series


TEST_START_DATE = di.TEST_START_DATE
TEST_COL_NM = 'a'
TEST_DATA_LIST = [1, 2]

TEST_DATE_INDEX = di.TEST_DATE_INDEX

TEST_SERIES = pd.Series(name=TEST_COL_NM, data=TEST_DATA_LIST,
                        index=TEST_DATE_INDEX.get_pd_index())
TEST_DSERS = DataSeries(TEST_SERIES)
TEST_TIME_UNIT = di.MONTHLY


def get_test_dseries(dsers: DataSeries):
    """
    Deepcopies the dsers. This is useful for keeping test data isolated.

    Without deepcopying, one test could modify the dsers. And the next
    test that uses the dsers would have the first test's modifications.
    This would lead to very confusing behavior.
    """
    return copy.deepcopy(dsers)


def make_test_dsers(values, index=di.TEST_DATE_INDEX3):
    """
    Right now this makes series of length three.
    We should make this more flexible in the future.
    """
    assert isinstance(values, list)
    return DataSeries(pd.Series(data=values, index=index.get_pd_index()))
