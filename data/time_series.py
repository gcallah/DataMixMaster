"""
This is our interface to our countries data.
We never expect our users to add or delete countries (unless
Putin signs up!) so we make no provisions for that.
"""
import data.db_connect as dbc
import data.data_fmts as dfmt
import data.domain as dom
import data.freq as frq

TIME_SERIES_COLLECT = 'time_series'

# times series fields:
NAME = 'name'
FREQ = 'freq'
DATA_TYPE = 'data_type'
COL_HDRS = 'col_headers'
DATA = 'data'

REQ_FLDS = [NAME, FREQ, DATA_TYPE, COL_HDRS, DATA]

KNOWN_TIME_SERIES = 'daily_silver_prices'


def fetch_time_series(name, fmt=dfmt.JSON):
    """
    Fetch a time series by name.
    """
    db_nm = dbc.setup_connection(dbc.TIME_SERIES_DB)
    rec = dbc.fetch_one(db_nm, TIME_SERIES_COLLECT, filters={NAME: name})
    if rec is not None:
        if fmt == dfmt.JSON:
            rec[dbc.DB_ID] = str(rec[dbc.DB_ID])
        elif fmt == dfmt.CSV:
            pass
        else:
            raise ValueError(f'(Invalid format for time series: {fmt=}')
    return rec


def time_series_exists(name):
    return fetch_time_series(name) is not None


def create_time_series(tseries_flds):
    """
    Creates a new time_series doc in the db.

    Otherwise, return DB ID of new record.
    """
    print(f'{tseries_flds=}')
    for fld_nm in REQ_FLDS:
        if fld_nm not in tseries_flds:
            raise ValueError(f'Missing field for tseries: {fld_nm}')
    if time_series_exists(tseries_flds[NAME]):
        raise ValueError(f"{dbc.DUP} time series: {tseries_flds[NAME]}")
    elif not frq.is_valid_freq(tseries_flds[FREQ]):
        raise ValueError(f'Invalid freq: {tseries_flds[FREQ]=}')
    elif not dom.is_valid_domain(tseries_flds[DATA_TYPE]):
        raise ValueError(f'Invalid data type: {tseries_flds[DATA_TYPE]=}')
    else:
        db_nm = dbc.setup_connection(dbc.TIME_SERIES_DB)
        return dbc.insert_doc(db_nm, TIME_SERIES_COLLECT, tseries_flds)


def del_time_series(name):
    db_nm = dbc.setup_connection(dbc.TIME_SERIES_DB)
    return dbc.del_one(db_nm, TIME_SERIES_COLLECT, {NAME: name})


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of time series data module.")
    print(f'{fetch_time_series()=}')


if __name__ == '__main__':
    main()
