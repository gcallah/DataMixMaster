import typing
import pandas as pd

import common.time_fmts as tfmt


def parse_period_code(stype) -> typing.Tuple[int, str]:
    n = int(stype[0])
    p = stype[1].upper()
    if p == tfmt.QUARTER:
        n *= 3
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
