# Copyright © 2020 API MixMaster LLC. All rights reserved.
from datetime import datetime

import pandas as pd

from source.constants import TIME_SERIES
from source.key.make import make_pk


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
        "key_type": 3,
        "pk_tokens":
        [
            {
                "col": "y",
                "fmt": "%Y"
            },
            {
                "col": "m",
                "fmt": "%m"
            },
            {
                "col": "day_of_month",
                "fmt": "%d"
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
        "key_type": 3,
        "pk_tokens":
        [
            {
                "col": "y",
                "fmt": "%y"
            },
            {
                "col": "m",
                "fmt": "%B"
            },
            {
                "col": "day_of_year",
                "fmt": "%j"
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
        "key_type": 3,
        "pk_tokens":
        [
            {
                "col": "y",
                "fmt": "%Y"
            },
            {
                "col": "month & day",
                "fmt": "%m/%d"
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
        "key_type": 3,
        "pk_tokens":
        [
            {
                "col": "month & day",
                "fmt": "%m/%d"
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
    )
    df = make_pk(api, df)
    assert df.equals(correct_df)
