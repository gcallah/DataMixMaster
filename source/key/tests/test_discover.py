# Copyright © 2020 API MixMaster LLC. All rights reserved.
"""
Tests for the discover.py file.
"""

import pandas as pd

import common.time_fmts as tfmt
from source.constants import TIME_SERIES, GEOGRAPHIC, POSTAL_CODE
from source.key.discover import PKDiscover


def test_time_series_daily_pk():
    """
    Test that we can correctly pick out a daily time series from a pandas
    DataFrame.
    """
    correct_index = pd.date_range(start='1/1/2020', periods=10, freq='D')

    df = pd.DataFrame({
        'A': pd.Timestamp('20200101'),
        'B': pd.date_range(start='1/1/1992', periods=10, freq='M'),
        'C': pd.date_range(start='1/1/2020', periods=10, freq='Y'),
        'D': [i for i in range(0, 10)],
        'E': ['ann', 'brad', 'cloe', 'dan', 'erin',
              'fred', 'gel', 'hermes', 'iseult', 'john'],
        'F': None,
        'G': pd.date_range(start='1/1/2020', periods=10, freq='2D'),
        'H': pd.Series(correct_index)
    })

    df = PKDiscover(
        dtype=TIME_SERIES,
        stype='1' + tfmt.DAY
    ).set_pk(df)

    assert df.index.equals(correct_index)


def test_time_series_every_other_day_pk():
    """
    Test that we can correctly pick out an every-other-day time series from a
    pandas DataFrame.
    """
    correct_index = pd.date_range(start='1/1/2020', periods=10, freq='2D')

    df = pd.DataFrame({
        'A': pd.Timestamp('20200101'),
        'B': pd.date_range(start='1/1/1992', periods=10, freq='2M'),
        'C': pd.date_range(start='1/1/2020', periods=10, freq='2Y'),
        'D': [i for i in range(0, 20, 2)],
        'E': ['ann', 'brad', 'cloe', 'dan', 'erin',
              'fred', 'gel', 'hermes', 'iseult', 'john'],
        'F': None,
        'G': pd.date_range(start='1/1/2020', periods=10, freq='D'),
        'H': pd.Series(correct_index)
    })

    df = PKDiscover(
        dtype=TIME_SERIES,
        stype='2' + tfmt.DAY
    ).set_pk(df)

    assert df.index.equals(correct_index)


def test_geographic_postal_code_pk():
    """
    Test that we can correctly pick out a postal code column from a
    pandas DataFrame.
    """
    correct_index = pd.Index(
        ['11000', '11001', '11002', '11003', '11004',
         '11005', '11006', '11007', '11008', '11010']
    )

    df = pd.DataFrame({
        'A': pd.Timestamp('20200101'),
        'B': pd.date_range(start='1/1/1992', periods=10, freq='2M'),
        'C': pd.date_range(start='1/1/2020', periods=10, freq='2Y'),
        'D': [i for i in range(0, 20, 2)],
        'E': ['ann', 'brad', 'cloe', 'dan', 'erin',
              'fred', 'gel', 'hermes', 'iseult', 'john'],
        'F': None,
        # The following has a repeated entry. So it cannot be a pk
        'G': ['11000', '11000', '11002', '11003', '11004',
              '11005', '11006', '11007', '11008', '11010'],
        'H': pd.Series(correct_index)
    })

    df = PKDiscover(
        dtype=GEOGRAPHIC,
        stype=POSTAL_CODE
    ).set_pk(df)

    assert df.index.equals(correct_index)
