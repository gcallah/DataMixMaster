"""
Code to add a FRED datasource.
"""
import typing as t
import sys
import os

# import with `from` to shorten lines later.
from data.apis import RENAME, DROP, asmbl_api_doc, create_api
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


def add_data_source(name: str, stype: str, series_id: str, cat_code: str,
                    domain_type: t.Optional[str] = None,
                    descr=None, cite=None):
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
    fred_cols = {
        FRED_DATA_COL: {RENAME: name},
        REALTIME_START: {DROP: True},
        REALTIME_END: {DROP: True}
    }
    fred_params = {
        SERIES_ID: series_id,
        API_KEY_FLD: FRED_API_KEY,
        FILE_TYPE_FLD: FILE_TYPE
    }
    fields = asmbl_api_doc(f'{name} {FRED_CITE}',
                           stype,
                           series_id,
                           cat_code,
                           domain_type,
                           FRED_OBSERVATIONS,
                           FRED_COL_HDR_KIND,
                           FRED_OBSERVATIONS,
                           FRED_DATA_KIND,
                           FRED_URL,
                           cols=fred_cols,
                           params=fred_params,
                           cite=cite,
                           descr=descr)
    return create_api(series_id, **fields)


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
