"""
Our interface to our own time series data.
For now we are limiting this to series with a date and a single value.
"""
from common.constants import (
    FREQ,
    NAME,
)
import backendcore.data.db_connect as dbc
import data.data_fmts as dfmt
import data.domain as dom
import data.freq as frq

TIME_SERIES_COLLECT = 'time_series'

# times series fields:
TITLE = 'title'
DATA_TYPE = 'data_type'
COL_HDRS = 'col_headers'
DATA = 'data'
DESCR = 'descr'  # optional

DATE_IDX = 0
VAL_IDX = 1

REQ_FLDS = [NAME, TITLE, FREQ, DATA_TYPE, COL_HDRS, DATA]

KNOWN_TIME_SERIES = 'daily_silver_prices'


def time_series_to_csv(json_rec):
    csv_str = f'"{json_rec[TITLE]}"'
    csv_str += '\n'
    col_hdrs = json_rec[COL_HDRS]
    csv_str += f'"{col_hdrs[DATE_IDX]}","{col_hdrs[VAL_IDX]}"'
    csv_str += '\n'
    # get data fields
    for rec in json_rec[DATA]:
        for fld in rec:
            csv_str += f'"{fld}",{rec[fld]}'
        csv_str += '\n'
    return f'{csv_str}'


def fetch_time_series(name, fmt=dfmt.CSV):
    """
    Fetch a time series by name.
    """
    db_nm = dbc.setup_connection(dbc.TIME_SERIES_DB)
    print(f'fetching time series from {db_nm=} and {TIME_SERIES_COLLECT=}')
    rec = dbc.fetch_one(db_nm, TIME_SERIES_COLLECT, filters={NAME: name})
    if rec is not None:
        if fmt == dfmt.JSON:
            rec[dbc.DB_ID] = str(rec[dbc.DB_ID])
            return rec
        elif fmt == dfmt.CSV:
            return time_series_to_csv(rec)
        else:
            raise ValueError(f'Invalid format for time series: {fmt=}')
    return None


def time_series_exists(name):
    return fetch_time_series(name) is not None


def create_time_series(tseries_flds):
    """
    Creates a new time_series doc in the db.

    Otherwise, return DB ID of new record.
    """
    for fld_nm in REQ_FLDS:
        if fld_nm not in tseries_flds:
            raise ValueError(f'Missing field for tseries: {fld_nm}')
    if time_series_exists(tseries_flds[NAME]):
        raise ValueError(f"{dbc.DUP} time series: {tseries_flds[NAME]}")
    elif not frq.is_valid_freq(tseries_flds[FREQ]):
        raise ValueError(f'Invalid freq: {tseries_flds[FREQ]=}')
    elif not dom.is_valid(tseries_flds[DATA_TYPE]):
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
