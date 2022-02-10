"""
Code to add a FRED datasource.
"""
import typing as t
import sys
import os

import data.db_connect as dbc
import data.apis as apis
import common.log as lg


FRED = 'FRED'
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

db_nm = dbc.setup_connection(dbc.API_DB)


def add_data_source(name: str, stype: str, series_id: str, cat_code: str,
                    domain_type: t.Optional[str] = None):
    """
    Adds a FRED datasource to our DB.

    Parameters
    ----------
    name
    stype
    series_id: from FRED
    cat_code: from our DB cats collection
    domain_type

    Returns
    -------

    """
    return dbc.insert_doc(db_nm, apis.API_COLLECT,
                          _assemble_api_dict(f'{name} {FRED_CITE}', stype,
                                             series_id, cat_code, domain_type))


def _assemble_api_dict(
        name: str,
        stype: str,
        series_id: str,
        cat_code: str,
        domain_type: str,
):
    ret = {
        apis.ACTIVE: True,
        apis.API_ID: FRED + series_id,
        apis.API_NM: name,
        apis.DESCR: '',
        apis.CAT: cat_code,
        apis.DTYPE: apis.TIME_SERIES,
        apis.STYPE: stype,
        apis.COL_HDR_PATH: [FRED_OBSERVATIONS],
        apis.COL_HDR_KIND: FRED_COL_HDR_KIND,
        apis.DATA_PATH: [FRED_OBSERVATIONS],
        apis.DATA_KIND: FRED_DATA_KIND,
        apis.URL: FRED_URL,
        apis.COLS: {
            FRED_DATA_COL: {
                apis.RENAME: name,
            },
            REALTIME_START: {
                apis.DROP: True,
            },
            REALTIME_END: {
                apis.DROP: True,
            }
        },
        apis.PARAMS: {
            SERIES_ID: series_id,
            API_KEY_FLD: FRED_API_KEY,
            FILE_TYPE_FLD: FILE_TYPE,
        }
    }
    if domain_type:
        ret[apis.COLS][FRED_DATA_COL][apis.DOMAIN_TYPE] = domain_type
    return ret


# CLI Fields
NM_POS = 1
STYPE_POS = 2
SERIES_ID_POS = 3
CAT_POS = 4
DOMAIN_TYPE_POS = 5


def _main():
    if len(sys.argv) < 5:
        lg.log_info(
            f"Usage: {sys.argv[0]} name stype series_id cat_code [domain type]"
        )
        sys.exit(1)
    domain_type = None
    if len(sys.argv) == DOMAIN_TYPE_POS + 1:
        domain_type = sys.argv[DOMAIN_TYPE_POS]
    add_data_source(
        sys.argv[NM_POS],
        sys.argv[STYPE_POS],
        sys.argv[SERIES_ID_POS],
        sys.argv[CAT_POS],
        domain_type
    )


if __name__ == '__main__':
    _main()
