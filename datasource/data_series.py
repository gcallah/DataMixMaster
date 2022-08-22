import copy
import functools
import random
import pandas as pd

import datasource.col as col
import datasource.dtype as dtyp
import datasource.date_index as di
import datasource.domain as dom
import datasource.primary_key as pk
import datasource.freq as frq
import datasource.time_fmts as tfmt

REINDEX_METHOD = 'bfill'
REINDEX_LIMIT = 1
YEAR_BEGIN_OFFSET = pd.tseries.offsets.YearBegin(1)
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


def is_valid_sampling_func(f):
    return f in VALID_SAMPLING_FUNCS


def sample_func():
    return random.choice(VALID_SAMPLING_FUNCS)


def get_day_diff(from_day):
    return pd.to_timedelta(from_day, unit=PD_DAY)


class DataSeries():
    """
    Our wrapper around a pandas (for now) Series.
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
        self._FLOOR_METHODS = {
            (dtyp.TIME_SERIES, 'M'): self._floor_month,
            (dtyp.TIME_SERIES, 'Y'): self._floor_year
        }

    def __eq__(self, other):
        return self.series.equals(other.series)

    def typecast(self, new_type):
        if not col.is_valid_type(new_type):
            raise TypeError(f'Bad type for typecast: {type(new_type)=}')
        self.series = self.series.astype(new_type)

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

    def normalize_years(self):
        """
        This function will turn the dseries containing years
        into the format we like.

        So for example, let’s say our dseries's data is
            00
            01
            02

        It will turn those into our standard year formatting.
            2000
            2001
            2002
        """
        self.series = self.series.apply(tfmt.pad_num_str_year)

    def normalize_months(self):
        """
        This function turns the dseries containing months
        into the format we like.

        So for example, let’s say our dseries's data is
            January
            February
            April

        It turns those into our standard month formatting.
            01
            02
            03
        """
        first_val = self.series.iloc[0]
        print(f'{first_val=}')
        try:
            if isinstance(first_val, int):
                self.series = self.series.apply(tfmt.int_month_to_num_str)
            # else it had better be a string!
            elif first_val.isnumeric():
                print('Applying pad_num_str_month')
                self.series = self.series.apply(tfmt.pad_num_str_month)
            # else it should be full month name:
            else:
                self.series = self.series.apply(tfmt.month_name_to_num_str)
        except Exception as e:
            print(e)
            raise ValueError(f'Invalid month column: {first_val=}')

    def normalize_days(self):
        """
        This function will turn the dseries containing days
        into the format we like.

        So for example, let’s say our dseries's data is
            1
            2
            3

        It will turn those into our standard day formatting.
            01
            02
            03
        """
        self.series = self.series.apply(tfmt.pad_num_str_day)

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

    def interpolate(self, freq_str, dtype, old_freq, method=LINEAR):
        """
        Transforms a series to the given frequency by applying the given
        interpolation method. For transforming from l2s.
        """
        diff = 0
        if len(self.series) >= 2:
            diff = self.series.iloc[1] - self.series.iloc[0]
        self._reindex(freq_str, dtype, old_freq)
        self.floor(dtype, frq.Freq(freq_str))
        self.series.iloc[0] = diff
        self.series.interpolate(method, inplace=True)

    def _reindex(self, freq_str: str, dtype: str, old_freq: frq.Freq):
        """
        Reindexes a *series* to the new freq.
        """
        end = self.series.index[-1].to_pydatetime()
        start = tfmt.beg_period(old_freq.get_unit(), old_freq.get_freq(),
                                self.series.index[0].to_pydatetime())
        dt_range = di.DateIndex(start=start, end=end, freq=freq_str)
        dt_range.set_name(pk.get_common_pk_nm(dtype, old_freq))
        self.series = self.series.reindex(
            dt_range.get_index(),
            method=REINDEX_METHOD,
            limit=REINDEX_LIMIT
        )

    def is_unique(self):
        return self.series.is_unique

    def floor(self, dtype, freq: frq.Freq):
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
        unit = freq.get_unit()
        if (dtype, unit) in self._FLOOR_METHODS:
            self._FLOOR_METHODS[(dtype, unit)]()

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


"""
Some random funcs involving data series, all should be converted to
use the above class.
"""


def linear(series: pd.Series,
           dtype: str,
           freq_str: str,
           old_freq: str,
           origin: str) -> pd.Series:
    # todo: use origin parameter
    dsers = DataSeries(series=series)
    dsers.interpolate(freq_str=freq_str, dtype=dtype, old_freq=old_freq)
    return dsers.series


AGG_PCNT_CHANGE_INITIAL = 1


def agg_pcnt_change(series: pd.Series):
    """
    Aggregates the net percent change over a time series.
    """
    return functools.reduce(
        lambda x, y: x + x*y,
        series,
        AGG_PCNT_CHANGE_INITIAL
    )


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
                    old_freq: str) -> pd.Series:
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
    # this relying on specific indices must disappear soon!
    new_unit = new_freq[frq.UNIT_LOC]
    new_freq = int(new_freq[frq.FREQ_LOC])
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


# maps domain types to the method used to transform
# a dataset from a longer time to a shorter one.
L2S_METHODS = {
    # dom.TOTAL: dfr.l2s_div,
    dom.CUMULATIVE: linear,
    # dom.PCNT_CHANGE: dfr.l2s_div,
    dom.DEFAULT: fwd_fill,
}


def l2s_col(colmn: col.Col,  # noqa CFQ002
            series: DataSeries,
            freq: str,
            func: str = None,
            origin: str = DEF_ORIGIN,
            label: str = None,
            closed: str = None):
    """
    Convert column from a shorter to a longer period column.
    """
    pass


# maps domain types to the method used to transform
# a dataset from a shorter time to a longer one.
S2L_METHODS = {
    dom.TOTAL: SUM,
    dom.CUMULATIVE: LAST,
    dom.PCNT_CHANGE: agg_pcnt_change,
    dom.DEFAULT: MEAN,
    None: MEAN,
}


def s2l_col(colmn: col.Col,  # noqa CFQ002
            series: DataSeries,
            freq: str,
            func: str = None,
            origin: str = DEF_ORIGIN,
            label: str = None,
            closed: str = None):
    """
    Convert column from a shorter to a longer period column.
    """
    if not isinstance(series, DataSeries):
        raise TypeError(f'Bad series param in s2l_col: {type(series)=}')
    if not func:
        func = S2L_METHODS[colmn.get_domain()]
    try:
        series.typecast(FLOAT64)
        colmn.set_type(FLOAT64)
    except ValueError:
        series.resample_and_agg(freq, FIRST, origin=DEF_ORIGIN)
    else:
        series.resample_and_agg(freq, func, origin=origin, label=label,
                                closed=closed)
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
