"""
This is our interface to our api data.
"""
import typing as t

from common.constants import SUCCESS
import common.api_consts as apic
import common.log as lg

import data.db_connect as dbc
import data.cats as cats

TIME_SERIES = 'time series'

API_EXISTS = -1
API_DOESNT_EXIST = -2
INVALID_STYPE = -3
INVALID_CAT_CODE = -4

API_COLLECT = 'APIs'

# API fields
API_ID = 'API_ID'
API_NM = 'name'
CAT_CODE = cats.CAT_CODE
CAT_CODE2 = f'{cats.CAT_CODE}2'
DTYPE = 'dtype'
STYPE = 'stype'
ACTIVE = 'active'
DESCR = 'descr'
URL = 'url'
CITE = 'cite'
COL_HDR_PATH = 'col_hdr_path'
COL_HDR_KIND = 'col_hdr_kind'
DATA_PATH = 'data_path'
DATA_KIND = 'data_kind'
COLS = 'cols'
DOMAIN = apic.DOMAIN
DOMAIN_TYPE = DOMAIN  # eliminating old domain_type!
DROP = 'drop'
RENAME = 'rename'
PARAMS = 'params'
SUBSET = 'APIsubset'
IS_SUBSET_MBR = 1  # marks API a member of an API subset


def _get_filters(
    active_only: bool,
    cat_code: t.Optional[str],
    subset_nm: t.Optional[str],
):
    """
    Assembles the filters for fetching APIs.
    """
    filters = {}
    if active_only:
        filters[ACTIVE] = active_only
    if cat_code:
        filters[CAT_CODE] = cat_code
    if subset_nm:
        filters[f'{SUBSET}.{subset_nm}'] = IS_SUBSET_MBR
    return filters


def fetch_APIs(
    active_only: bool = True,
    cat_code: t.Optional[str] = None,
    subset_nm: t.Optional[str] = None,
):
    """
    Fetches APIs. Optionally filter which APIs to fetch with the
    following parameters:

    active_only: If True (default), returns only active APIs.
                 If False, returns active and inactive APIs.
    cat_code: If None (default), does not filter APIs by category.
              If a string, returns APIs only belonging to a category with
              that code.
    subset_nm: If None (default), does not filter APIs by what API subsets.
               If a string, returns APIs only belonging to the subset.
    """
    filters = _get_filters(active_only, cat_code, subset_nm)
    db_nm = dbc.setup_connection(dbc.API_DB)
    return dbc.select(db_nm, API_COLLECT, filters=filters,
                      sort=dbc.ASC, sort_fld=API_NM)


def search_APIs(regex: str):
    """
    Searches APIs by regex.
    We might need to add:
    subset_nm: If None (default), does not filter APIs by what API subsets.
               If a string, returns APIs only belonging to the subset.
    We're going to process the return of search_collection here:
        a little inefficient, but we get a much more efficient return.
    We might look to improve this later.
    """
    db_nm = dbc.setup_connection(dbc.API_DB)
    matching_apis = dbc.search_collection(db_nm,
                                          API_COLLECT,
                                          API_NM,
                                          regex,
                                          active=True)
    ret = []
    for api in matching_apis:
        ret.append(
            {
                dbc.DB_ID: api[dbc.DB_ID],
                API_ID: api[API_ID],
                API_NM: api[API_NM],
                CAT_CODE: api[CAT_CODE],
                CAT_CODE2: api.get(CAT_CODE2, '')
            }
        )
    return ret


def fetch_API(api_id: str):
    """
    Fetch the info for one API by id.
    """
    db_nm = dbc.setup_connection(dbc.API_DB)
    return dbc.fetch_one(db_nm, API_COLLECT, filters={API_ID: api_id})


def API_list_to_API_dict(API_list):
    """
    Given a list of APIs, convert it to a dict of APIs,
    with API_ID as the key.
    """
    API_dict = {}
    for API in API_list:
        API_dict[API[API_ID]] = API
    return API_dict


def fetch_APIs_as_dict(
    active_only: bool = True,
    cat_code: t.Optional[str] = None,
    subset_nm: t.Optional[str] = None,
) -> dict:
    """
    For backwards compatibility, we provide a way to
    fetch APIs so they come back as they used to.
    """
    API_list = fetch_APIs(active_only, cat_code, subset_nm)
    return API_list_to_API_dict(API_list)


def create_api(api_flds):
    """
    Creates a new API doc in the db.
    Freq errors should be checked before calling this!
    Return DB ID of new record.
    """
    db_nm = dbc.setup_connection(dbc.API_DB)
    lg.log_debug(f'{api_flds=}')
    if API_exists(api_flds[API_ID]):
        raise ValueError(f'{dbc.DUP} API: {api_flds[API_ID]}')
    elif not cats.cat_exists(api_flds[CAT_CODE]):
        raise ValueError(f'Invalid category: {api_flds[CAT_CODE]}')
    elif CAT_CODE2 in api_flds:
        if not cats.cat_exists(api_flds[CAT_CODE2]):
            raise ValueError(f'Invalid category: {api_flds[CAT_CODE2]}')
        elif api_flds[CAT_CODE2] == api_flds[CAT_CODE]:
            raise ValueError('First category cannot be the same as second.')
    ret = dbc.insert_doc(db_nm, API_COLLECT, api_flds)
    return ret


def API_exists(api_id: str):
    """
    Is an API with this id already in the DB?
    Returns True is so, else False.
    """
    API = fetch_API(api_id)
    return API is not None


def del_api(api_id: str):
    """
    Deletes an API.
    If the api id doesn't exist,
        return API_DOESNT_EXIST.
    Otherwise, return SUCCESS
    """
    if not API_exists(api_id):
        return API_DOESNT_EXIST
    else:
        db_nm = dbc.setup_connection(dbc.API_DB)
        dbc.del_one(db_nm, API_COLLECT,
                    {API_ID: api_id})
        return SUCCESS


# For Testing:

TEST_SUBSET = 'KouKou'
TEST_API_ID = '9999999999999'
TEST_API_NM = 'Personal Saving Rate'
TEST_DESCR = 'Personal Saving Rate'
TEST_DTYPE = 'time series'
TEST_STYPE = '1M'
TEST_COL_HDR_PATH = ['observations']
TEST_COL_HDR_KIND = 'key'
TEST_DATA_PATH = ['observations']
TEST_DATA_KIND = 'value'
TEST_URL = 'https://api.stlouisfed.org/fred/series/observations'
TEST_PARAMS = {
    "series_id": "PSAVERT",
    "api_key": "26892ccbc0c367e7cbd799c6181ee8d6",
    "file_type": "json"
}

TEST_API_FLDS = {
    API_ID: TEST_API_ID,
    ACTIVE: True,
    API_NM: TEST_API_NM,
    DESCR: TEST_DESCR,
    CAT_CODE: cats.A_KNOWN_CAT_CODE,
    DTYPE: TEST_DTYPE,
    STYPE: TEST_STYPE,
    COL_HDR_PATH: TEST_COL_HDR_PATH,
    COL_HDR_KIND: TEST_COL_HDR_KIND,
    DATA_PATH: TEST_DATA_PATH,
    DATA_KIND: TEST_DATA_KIND,
    URL: TEST_URL,
    PARAMS: TEST_PARAMS,
    SUBSET: {TEST_SUBSET: IS_SUBSET_MBR},
}


def create_test_api() -> str:
    """
    Inserts an API into our database. Returns the API's id.
    """
    ret = create_api(TEST_API_FLDS)
    # If we try to insert an API that already exists while testing,
    # that is definitly an error that should break the test.
    if ret == API_EXISTS:
        raise ValueError(f"An API with id (id={TEST_API_ID}) already exists!")
    return TEST_API_ID
