import functools
import pandas as pd

import datasource.col as col
import datasource.dtype as dtyp
import datasource.date_index as di
import datasource.domain as dom
import datasource.primary_key as pk
import datasource.stype as styp
import datasource.time_fmts as tfmt

LINEAR = 'linear'
REINDEX_METHOD = 'bfill'
REINDEX_LIMIT = 1
YEAR_BEGIN_OFFSET = pd.tseries.offsets.YearBegin(1)
PD_DAY = 'd'
# Sampling functions:
MEAN = 'mean'
LAST = 'last'
FIRST = 'first'
SUM = 'sum'

FLOAT64 = col.FLOAT64


def get_day_diff(from_day):
    return pd.to_timedelta(from_day, unit=PD_DAY)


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
        dt_range = di.DateIndex(start=start, end=end, freq=stype_str)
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
           stype_str: str,
           old_stype: str,
           origin: str) -> pd.Series:
    # todo: use origin parameter
    dsers = DataSeries(series=series)
    dsers.interpolate(stype_str=stype_str, dtype=dtype, old_stype=old_stype)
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


def l2s_div_beg(dsers: DataSeries, styp_str: str,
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


def l2s_div_current(dsers: DataSeries, freq: str, stype) -> pd.Series:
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


def fwd_fill(series: pd.Series,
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


DEF_ORIGIN = 'start_day'


# maps domain types to the default method used to transform
# a dataset from a shorter time to a longer one.
DOMAIN_TO_S2L_METHOD = {
    dom.TOTAL: SUM,
    dom.CUMULATIVE: LAST,
    dom.PCNT_CHANGE: agg_pcnt_change,
    dom.DEFAULT: MEAN,
    None: MEAN,
}


def s2l_col(colmn: col.Col,  # noqa CFQ002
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


# These constants must all be collected in one place!
TEST_START_DATE = '2020-01-01'
TEST_COL_NM = 'a'
TEST_DATA_LIST = [1, 2, 3]

TEST_DATE_INDEX = di.DateIndex(start=TEST_START_DATE,
                               periods=3,
                               freq=styp.ALT_MONTHLY,
                               name=dtyp.DATE)

TEST_SERIES = pd.Series(
    name=TEST_COL_NM,
    data=TEST_DATA_LIST,
    index=TEST_DATE_INDEX.get_index()
)
TEST_DSERS = DataSeries(TEST_SERIES)
