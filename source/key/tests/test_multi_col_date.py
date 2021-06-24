# Copyright © 2020 API MixMaster LLC. All rights reserved.
from datetime import datetime

import pandas as pd

from source.constants import TIME_SERIES, PANDAS_COL_AXIS
from source.key.make import make_pk
from source.key import multi_col_date
from source.key import make as make_key


def test_Ymd():
    """
    Test creating a date index from separate year, month, and day-of-month
    columns, respectively using python's inbuilt %Y, %m, and %d formats.

    (c.f. https://docs.python.org/3/library/datetime.html#strftime-and-strptime-format-codes)  # noqa
    """
    api = {
        "active": True,
        "name": "Opportunity Insights Job Postings",
        "descr": "Opportunity Insights Job Postings",
        "format": "csv",
        "dtype": TIME_SERIES,
        "stype": "1M",
        "url": "dummy url",
        make_key.KEY_TYPE: 3,
        multi_col_date.PK_TOKENS:
        [
            {
                multi_col_date.COL: "y",
                multi_col_date.FMT: "%Y"
            },
            {
                multi_col_date.COL: "m",
                multi_col_date.FMT: "%m"
            },
            {
                multi_col_date.COL: "day_of_month",
                multi_col_date.FMT: "%d"
            }
        ]
    }
    df = pd.DataFrame({
        'A': pd.Timestamp('20200101'),
        'B': pd.date_range(start='1/1/1992', periods=3, freq='2M'),
        'C': pd.date_range(start='1/1/2020', periods=3, freq='2Y'),
        'D': [i for i in range(0, 3, 1)],
        'E': ['ann', 'brad', 'cloe'],
        'F': None,
        # The following has a repeated entry. So it cannot be a pk
        'G': ['11000', '11000', '11002'],
        'y': [2020, 2020, 2020],
        'm': [1, 2, 3],
        'day_of_month': [1, 1, 1],
    })
    correct_df = df.copy().set_index(
        pd.date_range(
            start='1/1/2020', periods=3, freq='1MS'
        )
    ).drop(
        labels=[
            token[multi_col_date.COL]
            for token in api[multi_col_date.PK_TOKENS]
        ],
        axis=PANDAS_COL_AXIS
    )
    df = make_pk(api, df)
    assert df.equals(correct_df)


def test_yBj():
    """
    Test creating a date index from separate year, month, and day-of-year
    columns, respectively using python's inbuilt %y, %B, and %j formats.

    (c.f. https://docs.python.org/3/library/datetime.html#strftime-and-strptime-format-codes)  # noqa
    """
    api = {
        "active": True,
        "name": "Opportunity Insights Job Postings",
        "descr": "Opportunity Insights Job Postings",
        "format": "csv",
        "dtype": TIME_SERIES,
        "stype": "1M",
        "url": "dummy url",
        make_key.KEY_TYPE: 3,
        multi_col_date.PK_TOKENS:
        [
            {
                multi_col_date.COL: "y",
                multi_col_date.FMT: "%y"
            },
            {
                multi_col_date.COL: "m",
                multi_col_date.FMT: "%B"
            },
            {
                multi_col_date.COL: "day_of_year",
                multi_col_date.FMT: "%j"
            }
        ]
    }
    df = pd.DataFrame({
        'A': pd.Timestamp('20200101'),
        'B': pd.date_range(start='1/1/1992', periods=3, freq='2M'),
        'C': pd.date_range(start='1/1/2020', periods=3, freq='2Y'),
        'D': [i for i in range(0, 3, 1)],
        'E': ['ann', 'brad', 'cloe'],
        'F': None,
        # The following has a repeated entry. So it cannot be a pk
        'G': ['11000', '11000', '11002'],
        'y': ['99', '99', '99'],
        'm': ['January', 'February', 'March'],
        'day_of_year': ['001', '001', '001'],
    })
    correct_df = df.copy().set_index(
        pd.date_range(
            start='1/1/1999', periods=3, freq='1MS'
        )
    ).drop(
        labels=[
            token[multi_col_date.COL]
            for token in api[multi_col_date.PK_TOKENS]
        ],
        axis=PANDAS_COL_AXIS
    )
    df = make_pk(api, df)
    assert df.equals(correct_df)


def test_two_date_parts_one_col():
    """
    Test case where two date parts are in one column.
    """
    api = {
        "active": True,
        "name": "Opportunity Insights Job Postings",
        "descr": "Opportunity Insights Job Postings",
        "format": "csv",
        "dtype": TIME_SERIES,
        "stype": "1M",
        "url": "dummy url",
        make_key.KEY_TYPE: 3,
        multi_col_date.PK_TOKENS:
        [
            {
                multi_col_date.COL: "y",
                multi_col_date.FMT: "%Y"
            },
            {
                multi_col_date.COL: "month & day",
                multi_col_date.FMT: "%m/%d"
            }
        ]
    }
    df = pd.DataFrame({
        'A': pd.Timestamp('20200101'),
        'B': pd.date_range(start='1/1/1992', periods=3, freq='2M'),
        'C': pd.date_range(start='1/1/2020', periods=3, freq='2Y'),
        'D': [i for i in range(0, 3, 1)],
        'E': ['ann', 'brad', 'cloe'],
        'F': None,
        # The following has a repeated entry. So it cannot be a pk
        'G': ['11000', '11000', '11002'],
        'y': [2020, 2020, 2020],
        'month & day': ['01/01', '02/01', '03/01']
    })
    correct_df = df.copy().set_index(
        pd.date_range(
            start='1/1/2020', periods=3, freq='1MS'
        )
    ).drop(
        labels=[
            token[multi_col_date.COL]
            for token in api[multi_col_date.PK_TOKENS]
        ],
        axis=PANDAS_COL_AXIS
    )
    df = make_pk(api, df)
    assert df.equals(correct_df)


def test_default_year():
    """
    Test that the default year (if none is provided) is the current year.
    """
    api = {
        "active": True,
        "name": "Opportunity Insights Job Postings",
        "descr": "Opportunity Insights Job Postings",
        "format": "csv",
        "dtype": TIME_SERIES,
        "stype": "1M",
        "url": "dummy url",
        make_key.KEY_TYPE: 3,
        multi_col_date.PK_TOKENS:
        [
            {
                multi_col_date.COL: "month & day",
                multi_col_date.FMT: "%m/%d"
            }
        ]
    }
    df = pd.DataFrame({
        'A': pd.Timestamp('20200101'),
        'B': pd.date_range(start='1/1/1992', periods=3, freq='2M'),
        'C': pd.date_range(start='1/1/2020', periods=3, freq='2Y'),
        'D': [i for i in range(0, 3, 1)],
        'E': ['ann', 'brad', 'cloe'],
        'F': None,
        # The following has a repeated entry. So it cannot be a pk
        'G': ['11000', '11000', '11002'],
        'y': [2020, 2020, 2020],
        'month & day': ['01/01', '02/01', '03/01']
    })
    correct_df = df.copy().set_index(
        pd.date_range(
            start=f'1/1/{datetime.today().year}', periods=3, freq='1MS'
        )
    ).drop(
        labels=[
            token[multi_col_date.COL]
            for token in api[multi_col_date.PK_TOKENS]
        ],
        axis=PANDAS_COL_AXIS
    )
    df = make_pk(api, df)
    assert df.equals(correct_df)
