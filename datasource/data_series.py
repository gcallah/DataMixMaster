import copy
import functools
import random
import pandas as pd

import common.time_fmts as tfmt
import datasource.col as col
import datasource.date_index as di
import datasource.primary_key as pk
import datasource.freq as frq

REINDEX_METHOD = 'bfill'
REINDEX_LIMIT = 1
PD_DAY = 'd'
# Sampling functions:
LINEAR = 'linear'
MEAN = 'mean'
LAST = 'last'
FIRST = 'first'
SUM = 'sum'

DEF_ORIGIN = 'start_day'

FLOAT64 = col.FLOAT64

FWD_FILL = 'ffill'

VALID_SAMPLING_FUNCS = [LINEAR, MEAN, LAST, FIRST, SUM]

NORMALIZED_YEAR_LEN = 4
NORMALIZED_MONTH_LEN = 2
NORMALIZED_DAY_LEN = 2

DONT_NEED_FLOOR = [frq.DAILY, frq.WEEKLY]


def is_valid_sampling_func(f):
    return f in VALID_SAMPLING_FUNCS


def sample_func():
    return random.choice(VALID_SAMPLING_FUNCS)


class DataSeries():
    """
    Our wrapper around a pandas (for now) Series.
    This is pretty much BS: doesn't really wrap pd.Series
    at all, since it both takes on as input and emits them.
    Should just be turned into functions for dealing with pd.Series.
    """
    def __init__(self, series=None):
        if isinstance(series, pd.Series):
            self.series = series
        else:
            try:
                self.series = pd.Series(data=series)
            except Exception:
                raise TypeError('Bad type for initing DataSeries: '
                                + f'{type(series)=}')

    def __eq__(self, other):
        return self.series.equals(other.series)

    def __getitem__(self, key):
        return self.series[key]

    def __iter__(self):
        for x in self.series:
            yield x

    def typecast(self, new_type):
        if not col.is_valid_type(new_type):
            raise TypeError(f'Bad type for typecast: {type(new_type)=}')
        try:
            self.series = self.series.astype(new_type)
        except Exception as e:
            print(f'Error type casting: {str(e)=}')
            raise e

    def get_type(self):
        return self.series.dtype

    def get_values(self):
        return self.series.tolist()

    def get_index(self):
        return self.series.index

    def get_pd_series(self):
        """
        This should rarely be used!
        """
        return self.series

    def resample_and_fwd_fill(self, freq, origin=DEF_ORIGIN):
        if not frq.is_valid_freq(freq):
            raise ValueError(f'Bad frequency in to_period: {freq=}')
        resampler = self.series.resample(freq, origin=origin)
        self.series = resampler.ffill()

    def resample_and_agg(self, freq, agg_func, origin=DEF_ORIGIN, label=None,
                         closed=None):
        if not frq.is_valid_freq(freq):
            raise ValueError(f'Bad frequency in to_period: {freq=}')
        resampler = self.series.resample(freq, origin=origin, label=label,
                                         closed=closed)
        self.series = resampler.agg(agg_func)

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
        self.series.fillna(method=method, inplace=True)

    def aggregate(self, func):
        """
        Pandas series.agg() has more possible params:
            we will add 'em if we need 'em.
        """
        self.series = self.series.agg(func)

    def apply_func(self, func):
        self.series = self.series.map(func)

    def is_unique(self):
        return self.series.is_unique


"""
Some funcs involving data series.
"""


def get_delta(from_day):
    return pd.to_timedelta(from_day, unit=PD_DAY)


def floor_month(series):
    """
    Adjust index dates back to the first of the month.
    """
    series.index = (series.index - get_delta(series.index.day - 1))


def floor_quarter(series):
    """
    Adjust index dates back to the first of the quarter.
    """
    pass


def year_offset():
    return pd.tseries.offsets.YearBegin(1)


def floor_year(series):
    """
    Adjust index dates back to the first of the year.
    """
    series.index = series.index - year_offset()


FLOOR_METHODS = {
    'M': floor_month,
    'Q': floor_quarter,
    'Y': floor_year
}


def floor(series, freq: frq.Freq):
    """
    This changes a DataSeries's start date to the beginning
    of the new period. This might cause problems!

    For instance, the day does not matter for a Monthly dataset.
    But Pandas requires the year, month, and day to be specified.
    So for ease of joining two DataSets after transformation,
    we pick the first date we can without changing the important
    date parts. For example, if '2020-01-21' is in the index,
    it will be normalized to `2020-01-01'.
    """
    unit = freq.get_unit()
    if unit in FLOOR_METHODS:
        FLOOR_METHODS[unit](series)
    else:
        raise ValueError(f'Invalid arg to floor(): {freq=}')


def reindex(pd_series, freq_str: str, dtype: str, old_freq: frq.Freq):
    """
    Reindexes a *pd_series* to the new freq.
    Why is this only called if the data is cumulative??
    """
    print(f'{pd_series.index[-1]=}')
    print(f'{pd_series.index[0]=}')
    print(f'{pd_series.index=}')
    print(f'{pd_series=}')
    end = pd_series.index[-1].to_pydatetime()
    approx_start = pd_series.index[0].to_pydatetime()
    start = tfmt.beg_period(old_freq.get_unit(), old_freq.get_freq(),
                            approx_start)
    print(f'{start=}')
    dt_range = di.DateIndex(start=start, end=end, freq=freq_str)
    dt_range.set_name(pk.get_default_pk_nm(dtype, old_freq))
    return pd_series.reindex(dt_range.get_pd_index(), method=REINDEX_METHOD,
                             limit=REINDEX_LIMIT)


def linear(series: DataSeries,
           dtype: str,
           freq_str: str,
           old_freq: str,
           origin: str) -> DataSeries:
    """
    reindex the dates, find the new floor date for the time period,
    and then interpolate the data.
    """
    pd_series = series.get_pd_series()
    reindex(pd_series, freq_str, dtype, old_freq)
    if freq_str not in DONT_NEED_FLOOR:
        floor(pd_series, frq.Freq(freq_str))
    pd_series.interpolate(LINEAR, in_place=True)
    return series


INITIAL_VAL = 1


def agg_pcnt_change(series: pd.Series):
    """
    Aggregates the net percent change over a time series.
    """
    new_val = functools.reduce(lambda x, y: x + x*y, series, INITIAL_VAL)
    return new_val - 1


def l2s_div_beg(dsers: DataSeries, freq_str: str,
                old_freq: frq.Freq) -> pd.Series:
    new_freq = frq.Freq(freq_str)
    pcf = tfmt.period_conv_factor(
        old_unit=old_freq.get_unit(),
        old_freq=old_freq.get_freq(),
        new_unit=new_freq.get_unit(),
        new_freq=new_freq.get_freq()
    )
    beg = tfmt.beg_period(old_freq.get_unit(), old_freq.get_freq())
    return dsers.series[dsers.series.index < str(beg)] * pcf


def l2s_div_current(dsers: DataSeries, new_freq: str,
                    old_freq: frq.Freq) -> pd.Series:
    """
    ** DEVELOPMENT IN PROGRESS **

    If we are part-way through a period, evenly divide into shorter
    component periods up to "now."

    So for example, suppose "now" is August 9th, 2021, and we're
    transforming a 1Y time series to a 1M. We should not divide year's
    value into 12 equal portions. Rather, we should divide them into seven
    equal parts ending in July.
    """
    old_unit = old_freq.get_unit()
    old_freq = old_freq.get_freq()
    new_unit = frq.get_unit(new_freq)
    new_freq = frq.get_freq(new_freq)
    conv_factor = tfmt.period_conv_factor(
        old_unit=old_unit,
        old_freq=old_freq,
        new_unit=new_unit,
        new_freq=new_freq)
    pcnt_through = tfmt.pcnt_through_period(unit=old_unit, freq=old_freq)
    pcf = conv_factor / pcnt_through
    beg = tfmt.beg_period(old_unit, old_freq)
    dsers.series = dsers.series[dsers.series.index < str(tfmt.now())]
    return dsers.series[dsers.series.index >= str(beg)] * pcf


def fwd_fill(series: DataSeries,
             dtype: str,
             new_freq: str,
             old_freq: str,
             origin: str) -> DataSeries:
    # convert date index to period index:
    series.to_period(freq=str(old_freq))
    # because we need a period index to do this:
    series.resample_and_fwd_fill(new_freq, origin=origin)
    # convert period index back to date index in pandas:
    series.to_dateindex()
    return series


TEST_START_DATE = di.TEST_START_DATE
TEST_COL_NM = 'a'
TEST_DATA_LIST = [1, 2]

TEST_DATE_INDEX = di.TEST_DATE_INDEX

TEST_SERIES = pd.Series(
    name=TEST_COL_NM,
    data=TEST_DATA_LIST,
    index=TEST_DATE_INDEX.get_pd_index()
)
TEST_DSERS = DataSeries(TEST_SERIES)

TEST_MIDMONTH_SERIES = pd.Series(
    name=TEST_COL_NM,
    data=TEST_DATA_LIST,
    index=di.TEST_MIDMONTH_DATE_INDEX.get_pd_index())

TEST_MIDYEAR_SERIES = pd.Series(
    name=TEST_COL_NM,
    data=TEST_DATA_LIST,
    index=di.TEST_MIDYEAR_DATE_INDEX.get_pd_index())


def get_test_dseries(dsers: DataSeries):
    """
    Deepcopies the dsers. This is useful for keeping test data isolated.

    Without deepcopying, one test could modify the dsers. And the next
    test that uses the dsers would have the first test's modifications.
    This would lead to very confusing behavior.
    """
    return copy.deepcopy(dsers)


def make_test_dsers(values):
    assert isinstance(values, list)
    return DataSeries(pd.Series(data=values))
