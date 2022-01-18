"""
This is our interface to our categories data.
"""
import typing as t

import data.db_connect as dbc
import data.cats as cats

import common.log as lg

SUCCESS = 0
API_EXISTS = -1
API_DOESNT_EXIST = -2

db_nm = dbc.get_db_variant(dbc.API_DB)
API_COLLECT = 'APIs'
API_ID = 'API_ID'
API_NM = 'name'
ACTIVE = 'active'
DESCR = 'descr'
DTYPE = 'dtype'
STYPE = 'stype'
COL_HDR_PATH = 'col_hdr_path'
COL_HDR_KIND = 'col_hdr_kind'
DATA_PATH = 'data_path'
DATA_KIND = 'data_kind'
URL = 'url'
PARAMS = 'params'
SUBSET = 'APIsubset'
IS_SUBSET_MBR = 1  # marks API a member of an API subset


# In the future, maybe we handle this differently.
dbc.connectDB()


def API_list_to_API_dict(API_list):
    """
    Given a list of APIs, convert it to a dict of APIs,
    with API_ID as the key.
    """
    API_dict = {}
    for API in API_list:
        API_dict[API[API_ID]] = API
    return API_dict


def _get_filters(active_only: bool, cat_code: t.Optional[str]):
    """
    Assembles the filters for fetching APIs.
    """
    filters = {}
    if active_only:
        filters[ACTIVE] = active_only
    if cat_code:
        filters[cats.CAT_CODE] = cat_code
    return filters


def fetch_APIs(
    active_only: bool = True,
    cat_code: t.Optional[str] = None,
):
    """
    Fetches APIs. Optionally filter which APIs to fetch with the
    following parameters:

    active_only: If True (default), returns only active APIs.
                 If False, returns active and inactive APIs.
    cat_code: If None (default), does not filter APIs by category.
              If a string, returns APIs only belonging to a category with
              that code.
    """
    if (filters := _get_filters(active_only, cat_code)):
        return dbc.select(db_nm, API_COLLECT, filters=filters)
    else:
        return dbc.fetch_all(db_nm, API_COLLECT)


def fetch_API(api_id: str):
    """
    Fetch one API by id.
    """
    return dbc.fetch_one(db_nm, API_COLLECT,
                         filters={API_ID: api_id})


def fetch_APIs_as_dict(
    active_only: bool = True,
    cat_code: t.Optional[str] = None,
) -> dict:
    """
    For backwards compatibility, we provide a way to
    fetch APIs so they come back as they used to.
    """
    API_list = fetch_APIs(active_only, cat_code)
    return API_list_to_API_dict(API_list)


def fetch_APIs_by_cat(cat: str, active_only: bool = True) -> dict:
    """
    Fetch all APIs for one category.

    *** DEPRECATED *** USE fetch_APIs INSTEAD ***
    """
    return fetch_APIs(active_only, cat)


def fetch_APIs_by_cat_as_dict(cat: str) -> dict:
    """
    For backwards compatibility, we provide a way to
    fetch APIs by cat so they come back as dict.
    """
    API_list = fetch_APIs_by_cat(cat)
    return API_list_to_API_dict(API_list)


def fetch_APIs_by_subset(subset_nm: str) -> dict:
    """
    Fetch all APIs belonging to the listed subsets.
    """
    return dbc.select(
        db_nm,
        API_COLLECT,
        {SUBSET: {subset_nm: IS_SUBSET_MBR}}
    )


def fetch_APIs_by_subset_as_dict(subset_nm: str) -> dict:
    """
    For backwards compatibility, we provide a way to
    fetch APIs by subset so they come back as dict.
    """
    API_list = fetch_APIs_by_subset(subset_nm)
    return API_list_to_API_dict(API_list)


def create_api(api_id: str, **kwargs):
    """
    Creates a new API.

    If an API already has the given code, return API_EXISTS.
    Otherwise, return SUCCESS
    """
    if API_exists(api_id):
        return API_EXISTS
    else:
        doc = {API_ID: api_id}
        doc.update(kwargs)
        dbc.insert_doc(db_nm, API_COLLECT,
                       doc)
    return SUCCESS


def API_exists(api_id: str):
    """
    Is an API with this id already in the DB?
    Returns True is so, else False.
    """
    API = fetch_API(api_id)
    lg.log_debug(f"{API=}")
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
        dbc.del_one(db_nm, API_COLLECT,
                    {API_ID: api_id})
        return SUCCESS


# For Testing:

TEST_SUBSET = 'KouKou'
TEST_API_ID = '1'
TEST_API_NM = 'Personal Saving Rate [FRED]'
TEST_DESCR = 'FRED Personal Saving Rate'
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


def create_test_api():
    """
    Inserts an API into our database. Returns the API's id.
    """
    ret = create_api(
        TEST_API_ID,
        **{
            ACTIVE: True,
            API_NM: TEST_API_NM,
            DESCR: TEST_DESCR,
            cats.CAT_CODE: cats.A_KNOWN_CAT_CODE,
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
    )
    # If we try to insert an API that already exists while testing,
    # that is definitly an error that should break the test.
    if ret == API_EXISTS:
        raise Exception("An API with id (id={TEST_API_ID}) already exists!")
    return TEST_API_ID
