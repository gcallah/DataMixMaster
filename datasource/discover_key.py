import typing
import numpy as np
import pandas as pd

import datasource.dtype as dtyp
import datasource.freq as frq
import datasource.time_fmts as tfmt

COL_NM_IDX = 0
SERIES_IDX = 1
DIST_IDX = 1
DATE_TIME_PD_TYPE = 'datetime64[ns]'


def discover(metadata: dict, df: pd.DataFrame) -> pd.DataFrame:
    """
    Attempts to find and create a DataFrame's index using heuristics for the
    DataSet's dtype and freq.
    """
    return set_pk(metadata.get(dtyp.DTYPE), metadata.get(frq.STYPE), df)


def set_pk(dtype, freq, df: pd.DataFrame) -> pd.DataFrame:
    """
    Find and format the DataFrame's primary key.
    """
    return df.set_index(find_pk(dtype, freq, df))


def find_pk(dtype, freq, df: pd.DataFrame) -> str:
    """
    Among columns with unique values, look for the best fit for the
    DataSet's dtype and freq.
    """
    # look at columns with only unique elements
    cols = [(nm, col) for nm, col in df.items() if is_unique(col)]
    # for each column measure distance from ideal primary key
    dists = map(lambda col: (col[COL_NM_IDX],
                             distance(dtype, freq, col[SERIES_IDX])), cols)
    # remove null measurements
    dists = filter(lambda dist: dist[DIST_IDX] is not None, dists)
    # find the one with minimum distance
    print('about to do min col dist')
    min_col_dist = min(dists,
                       default=None,
                       key=lambda dist: dist[DIST_IDX])
    print('back from min col dist')
    if not min_col_dist:
        raise Exception("Could not find primary key for DataSet.")
    # from that one, return the column name:
    return min_col_dist[COL_NM_IDX]


def parse_period_code(freq) -> typing.Tuple[int, str]:
    """
    Need to document what this quarter code means.
    """
    n = int(freq[tfmt.FREQ_LOC])
    p = freq[tfmt.UNIT_LOC].upper()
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


def distance(dtype, freq, series: pd.Series) -> float or None:
    """
    Determine how "far away" some column is from matching what we want for
    a key.
    """
    if dtype == dtyp.TIME_SERIES:
        return time_series_dist(freq, series)
    elif dtype == dtyp.GEOGRAPHIC:
        return postal_code_dist(series)
    elif dtype == dtyp.AGE:
        return age_dist(series)
    else:
        return None


def time_series_dist(freq: str, series: pd.Series) -> float or None:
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
    n, p = parse_period_code(freq)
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


def age_dist(freq: str, series: pd.Series) -> float or None:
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
    dists = delta - int(freq[tfmt.FREQ_LOC])
    return dists.mean()
