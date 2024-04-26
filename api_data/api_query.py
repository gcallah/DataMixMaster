"""
This is our interface to our api data.
"""
from common.api_consts import (
    ACTIVE, API_ID, API_NM, API_SUBSET, CAT_CODE, CAT_CODE2,
    COL_HDR_PATH, DATA_PATH,
    DESCR, DTYPE, PARAMS, STYPE, URL
)
from common.constants import SUCCESS
import common.log as lg

import backendcore.data.db_connect as dbc
import data.query as qry

import api_data.cat_query as cqry
from api_data.cat_query import A_KNOWN_CAT_CODE  # noqa F401

API_DB = dbc.API_DB
API_EXISTS = -1
API_DOESNT_EXIST = -2
INVALID_STYPE = -3
INVALID_CAT_CODE = -4

API_COLLECT = 'APIs'

# API fields
IS_SUBSET_MBR = 1  # marks API a member of an API subset


def _get_filters(
    active_only: bool,
    subset_nm: str,
    other_filts=None,
):
    """
    Assembles the filters for fetching APIs.
    """
    if other_filts:
        filters = other_filts
    else:
        filters = {}
    if active_only:
        filters[ACTIVE] = active_only
    if subset_nm:
        filters[f'{API_SUBSET}.{subset_nm}'] = IS_SUBSET_MBR
    return filters


def fetch_list(
    active_only: bool = True,
    subset_nm: str = None,
) -> list:
    """
    Fetches APIs. Optionally filter which APIs to fetch with the
    following parameters:

    active_only: If True (default), returns only active APIs.
                 If False, returns active and inactive APIs.
    subset_nm: If None (default), does not filter APIs by what API subsets.
               If a string, returns APIs only belonging to the subset.
    """
    filters = _get_filters(active_only, subset_nm)
    db_nm = dbc.setup_connection(API_DB)
    return dbc.select(db_nm, API_COLLECT, filters=filters,
                      sort=dbc.ASC, sort_fld=API_NM, no_id=True)


def fetch_API(api_id: str):
    """
    Fetch the info for one API by id.
    """
    db_nm = dbc.setup_connection(API_DB)
    return dbc.fetch_one(db_nm, API_COLLECT, filters={API_ID: api_id})


def fetch_dict(
    active_only: bool = True,
    subset_nm: str = None,
) -> dict:
    """
    Sometimes it is better to get a dict than a list.
    """
    return qry.list_to_dict(API_ID, fetch_list(active_only, subset_nm))


def fetch_IDs():
    db_nm = dbc.setup_connection(API_DB)
    filters = _get_filters(True, None)
    return dbc.select(db_nm, API_COLLECT, filters=filters,
                      proj=[API_ID], no_id=True)


def select(filters, proj=[], active_only=True):
    db_nm = dbc.setup_connection(API_DB)
    print(f'{db_nm=}')
    filters = _get_filters(active_only, None, other_filts=filters)
    return dbc.select(db_nm, API_COLLECT, filters=filters,
                      proj=proj, no_id=True)


def add(api_flds):
    """
    Creates a new API doc in the db.
    Freq errors should be checked before calling this!
    Return DB ID of new record.
    """
    db_nm = dbc.setup_connection(API_DB)
    lg.log_debug(f'{api_flds=}')
    if api_exists(api_flds[API_ID]):
        raise ValueError(f'{dbc.DUP} API: {api_flds[API_ID]}')
    elif not cqry.cat_exists(api_flds[CAT_CODE]):
        raise ValueError(f'Invalid category: {api_flds[CAT_CODE]}')
    elif CAT_CODE2 in api_flds:
        if not cqry.cat_exists(api_flds[CAT_CODE2]):
            raise ValueError(f'Invalid category: {api_flds[CAT_CODE2]}')
        elif api_flds[CAT_CODE2] == api_flds[CAT_CODE]:
            raise ValueError('First category cannot be the same as second.')
    ret = dbc.insert_doc(db_nm, API_COLLECT, api_flds)
    print(f'In create_api: {ret=}')
    return ret


def create_api(api_flds):
    """
    Deprecated: use `add()` instead.
    """
    return add(api_flds)


def update(filters, update_dict):
    db_nm = dbc.setup_connection(API_DB)
    print(f'{db_nm=}, {filters=}, {update_dict=}')
    dbc.update_doc(db_nm, API_COLLECT, filters, update_dict)


def update_api(filters, update_dict):
    """
    Deprecated: use `update()` instead.
    """
    return update(filters, update_dict)


def exists(api_id: str):
    """
    Is an API with this id already in the DB?
    Returns True is so, else False.
    """
    API = fetch_API(api_id)
    return API is not None


def api_exists(api_id: str):
    """
    Deprecated: use `exists()` instead.
    """
    return exists(api_id)


def delete(api_id: str):
    """
    Deletes an API.
    If the api id doesn't exist,
        return API_DOESNT_EXIST.
    Otherwise, return SUCCESS
    """
    if not api_exists(api_id):
        return API_DOESNT_EXIST
    else:
        db_nm = dbc.setup_connection(API_DB)
        dbc.del_one(db_nm, API_COLLECT,
                    {API_ID: api_id})
        return SUCCESS


def del_api(api_id: str):
    """
    Deprecated: use `delete()` instead.
    """
    return delete(api_id)


def main():
    print(fetch_IDs())


if __name__ == '__main__':
    main()


# For Testing:

TEST_SUBSET = 'KouKou'
TEST_API_ID = '9999999999999'
TEST_API_NM = 'Personal Saving Rate'
TEST_DESCR = 'Personal Saving Rate'
TEST_DTYPE = 'time series'
TEST_STYPE = '1M'
TEST_COL_HDR_PATH = ['observations']
TEST_DATA_PATH = ['observations']
TEST_URL = 'https://api.stlouisfed.org/fred/series/observations'
TEST_PARAMS = {
    "series_id": "PSAVERT",
    "api_key": "26892ccbc0c367e7cbd799c6181ee8d6",
    "file_type": "json"
}
TEST_CAT_CODE = 'MACRO'


TEST_API_FLDS = {
    API_ID: TEST_API_ID,
    ACTIVE: True,
    API_NM: TEST_API_NM,
    DESCR: TEST_DESCR,
    CAT_CODE: TEST_CAT_CODE,
    DTYPE: TEST_DTYPE,
    STYPE: TEST_STYPE,
    COL_HDR_PATH: TEST_COL_HDR_PATH,
    DATA_PATH: TEST_DATA_PATH,
    URL: TEST_URL,
    PARAMS: TEST_PARAMS,
    API_SUBSET: {TEST_SUBSET: IS_SUBSET_MBR},
}
