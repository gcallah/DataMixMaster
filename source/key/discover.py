# Copyright © 2020 API MixMaster LLC. All rights reserved.
"""
Provides the PrimaryKeyHelper class for discovering and applying
primary keys to our pandas DataFrames.
"""
import logging

import numpy as np
import pandas as pd

from source.common import TIME_SERIES, GEOGRAPHIC, AGE, DAILY, MONTHLY, \
    YEARLY, POSTAL_CODE

logger = logging.getLogger(__name__)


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
    #  a dict mapping (dtype, stype) to the standard API primary key name
    #   for that dtype and stype
    type_to_primary_key = {
        (TIME_SERIES, DAILY): 'date',
        (TIME_SERIES, MONTHLY): 'date',
        (TIME_SERIES, YEARLY): 'date',
        (GEOGRAPHIC, POSTAL_CODE): POSTAL_CODE,
        (AGE, YEARLY): AGE
    }

    if dtype in (TIME_SERIES, AGE):
        common_pk_nm = type_to_primary_key[(dtype, stype[1])]
    else:
        common_pk_nm = type_to_primary_key[(dtype, stype)]

    return common_pk_nm


class PrimaryKeyDiscover:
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
        df = self._format_pk(df, pk)
        return self._set_index(df)

    def _find_pk(self,
                 df: pd.DataFrame) -> str:
        """
        Among columns with unique values, look for the best fit for the
        DataSet's dtype and stype.
        """
        # look at columns with only unique elements
        cols = [(nm, col) for nm, col in df.items() if self._is_unique(col)]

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

    def _is_unique(self,
                   series: pd.Series):
        """
        If we can't determine if a series is unique, we'll just assume that it
        is.
        """
        try:
            return series.is_unique
        except TypeError:
            return True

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
            casted_series = series.astype('datetime64[ns]')
        except (ValueError, TypeError):
            # can't convert; therefore column probably isn't the primary key
            return None

        # from each element of the series subtract the next element
        delta = casted_series.subtract(casted_series.shift(-1))

        n = int(self.stype[0])
        p = self.stype[1].upper()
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

    def _format_pk(self,
                   df: pd.DataFrame,
                   pk: str) -> pd.DataFrame:
        """
        We rename the primary key to a common name to easily
        merge DataFrames later on.
        """
        common_pk_nm = get_common_pk_nm(self.dtype, self.stype)

        df = df.rename(columns={pk: common_pk_nm})

        self._cast_pk_type(df, common_pk_nm)

        return df

    def _cast_pk_type(self,
                      df: pd.DataFrame,
                      common_pk_nm: str):
        """
        Some pks are most useful when typed.
        """
        if self.dtype == TIME_SERIES:
            df[common_pk_nm] = df[common_pk_nm].astype('datetime64[ns]')

    def _set_index(self, df):
        common_pk_nm = get_common_pk_nm(self.dtype, self.stype)
        df = df.set_index(common_pk_nm)

        if self.dtype == TIME_SERIES:
            df.index = pd.to_datetime(df.index)
            df.index = df.index.to_period(self.stype)

        return df
