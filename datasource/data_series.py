import pandas as pd

import datasource.dtype as dtyp
import datasource.date_index as di
import datasource.primary_key as pk
import datasource.stype as styp
import datasource.time_fmts as tfmt

LINEAR = 'linear'
REINDEX_METHOD = 'bfill'
REINDEX_LIMIT = 1
YEAR_BEGIN_OFFSET = pd.tseries.offsets.YearBegin(1)
PD_DAY = 'd'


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
