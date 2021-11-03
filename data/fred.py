"""
Code to add a FRED datasource.
"""
import typing as t

import data.api_db as adb


FRED_OBSERVATIONS = 'observations'
FRED_COL_HDR_KIND = 'key'
FRED_DATA_KIND = 'value'
FRED_URL = 'https://api.stlouisfed.org/fred/series/observations'
FRED_DATA_COL = 'value'
REALTIME_START = 'realtime_start'
REALTIME_END = 'realtime_end'
SERIES_ID = 'series_id'
API_KEY_FLD = 'api_key'
FRED_API_KEY = '26892ccbc0c367e7cbd799c6181ee8d6'
FILE_TYPE_FLD = 'file_type'
FILE_TYPE = 'json'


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
        _assemble_api_dict(name, stype, series_id, cat, domain_type)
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
