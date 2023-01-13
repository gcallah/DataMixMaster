"""
This is our interface to our countries data.
We never expect our users to add or delete countries (unless
Putin signs up!) so we make no provisions for that.
"""
import data.db_connect as dbc

TIME_SERIES_COLLECT = 'time_series'

# times series fields:
NAME = 'name'


def fetch_time_series(name):
    """
    Fetch a time series by name.
    """
    db_nm = dbc.setup_connection(dbc.TIME_SERIES_DB)
    return dbc.fetch_one(db_nm, TIME_SERIES_COLLECT, filters={NAME: name})


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of time series data module.")
    print(f'{fetch_time_series()=}')


if __name__ == '__main__':
    main()
