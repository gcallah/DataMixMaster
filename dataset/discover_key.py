import typing
import numpy as np
import pandas as pd

import common.time_fmts as tfmt

DATE_TIME_PD_TYPE = 'datetime64[ns]'


def parse_period_code(stype) -> typing.Tuple[int, str]:
    """
    Need to document what this quarter code means.
    """
    n = int(stype[tfmt.FREQ_LOC])
    p = stype[tfmt.UNIT_LOC].upper()
    if p == tfmt.QUARTER:
        n *= tfmt.MONTHS_PER_QTR
        p = tfmt.END_MONTH
    return n, p


def is_unique(series: pd.Series):
    """
    If we can't determine if a series is unique, we'll just assume that it
    is.
    """
    try:
        return series.is_unique
    except TypeError:
        return True


def distance(dtype, stype, series: pd.Series) -> float or None:
    """
    Determine how "far away" some column is from matching what we want for
    a key.
    """
    # for now a local import! must fix!
    import source.data_set as ds
    if dtype == ds.TIME_SERIES:
        return time_series_dist(stype, series)
    elif dtype == ds.GEOGRAPHIC:
        return postal_code_dist(series)
    elif dtype == ds.AGE:
        return age_dist(series)
    else:
        return None


def time_series_dist(stype: str, series: pd.Series) -> float or None:
    """
    MUST REWRITE THIS COMMENT.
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
        time_series = series.astype(DATE_TIME_PD_TYPE)
    except (ValueError, TypeError):
        # can't convert; therefore column probably isn't the primary key
        return None
    # from each element of the series subtract the next element
    delta = time_series.subtract(time_series.shift(-1))
    n, p = parse_period_code(stype)
    period = np.timedelta64(n, p)
    dists = abs(delta / period) - 1
    return abs(dists.mean())


def postal_code_dist(series: pd.Series):
    """
    U.S. Postal codes are either five digits or ten digits w/ dash.
    If it matches this criterion, return 0, else None.
    """
    try:
        is_zip = series.apply(lambda x: x is None or len(x) == 5
                              or (len(x) == 10 and '-' in x)).all()
    except TypeError:  # raised if len(...) does not apply
        return None
    if is_zip:
        return 0
    return None


def age_dist(stype: int, series: pd.Series) -> float or None:
    """
    This calculates how far the data series is from the ideal age series
    which has each unit 1 apart.
    """
    try:
        int_series = series.astype('int64')
    except (ValueError, TypeError):
        # can't convert; therefore column probably isn't the primary key
        return None
    # from each element of the series subtract the next element
    delta = int_series.subtract(int_series.shift(-1))
    dists = delta - int(stype[tfmt.FREQ_LOC])
    return dists.mean()
