"""
*** NOT READY FOR PROD USE ***
*** NEED TO CONNECT TO MONGODB ***

Code to add a FRED datasource.
"""
import typing as t
import sys
import os

import data.json_db.api_db as adb
import common.log as lg


FRED_OBSERVATIONS = 'observations'
FRED_COL_HDR_KIND = 'key'
FRED_DATA_KIND = 'value'
FRED_URL = 'https://api.stlouisfed.org/fred/series/observations'
FRED_DATA_COL = 'value'
REALTIME_START = 'realtime_start'
REALTIME_END = 'realtime_end'
SERIES_ID = 'series_id'
API_KEY_FLD = 'api_key'
FRED_API_KEY = os.getenv('FAK', None)
FILE_TYPE_FLD = 'file_type'
FILE_TYPE = 'json'
FRED_CITE = '[FRED]'


def add_data_source(
        name: str,
        stype: str,
        series_id: str,
        cat: str,
        domain_type: t.Optional[str] = None,
):
    """
    Adds a FRED datasource to our DB.

    Parameters
    ----------
    name
    stype
    series_id
    cat
    domain_type

    Returns
    -------

    """
    adb.add_api(
        _assemble_api_dict(
            f'{name} {FRED_CITE}',
            stype,
            series_id,
            cat,
            domain_type
        )
    )


def _assemble_api_dict(
        name: str,
        stype: str,
        series_id: str,
        cat: str,
        domain_type: str,
):
    ret = {
        adb.ACTIVE: True,
        adb.NAME: name,
        adb.DESCR: name,
        adb.CAT: cat,
        adb.DTYPE: adb.TIME_SERIES,
        adb.STYPE: stype,
        adb.COL_HDR_PATH: [FRED_OBSERVATIONS],
        adb.COL_HDR_KIND: FRED_COL_HDR_KIND,
        adb.DATA_PATH: [FRED_OBSERVATIONS],
        adb.DATA_KIND: FRED_DATA_KIND,
        adb.URL: FRED_URL,
        adb.COLS: {
            FRED_DATA_COL: {
                adb.RENAME: name,
            },
            REALTIME_START: {
                adb.DROP: True,
            },
            REALTIME_END: {
                adb.DROP: True,
            }
        },
        adb.PARAMS: {
            SERIES_ID: series_id,
            API_KEY_FLD: FRED_API_KEY,
            FILE_TYPE_FLD: FILE_TYPE,
        }
    }
    if domain_type:
        ret[adb.COLS][FRED_DATA_COL][adb.DOMAIN_TYPE] = domain_type
    return ret


# CLI Fields
_NM_POS = 1
_STYPE_POS = 2
_SERIES_ID_POS = 3
_CAT_POS = 4
_DOMAIN_TYPE_POS = 5


def _main():
    if len(sys.argv) < 5:
        lg.log_info(
            f"Usage: {sys.argv[0]} name stype series_id cat [domain type]"
        )
        sys.exit(1)
    domain_type = None
    if len(sys.argv) == _DOMAIN_TYPE_POS + 1:
        domain_type = sys.argv[_DOMAIN_TYPE_POS]
    add_data_source(
        sys.argv[_NM_POS],
        sys.argv[_STYPE_POS],
        sys.argv[_SERIES_ID_POS],
        sys.argv[_CAT_POS],
        domain_type
    )


if __name__ == '__main__':
    _main()
