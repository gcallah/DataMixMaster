"""
This is our interface to our categories data.
"""
import typing as t

import common.log as lg

import data.db_connect as dbc
import data.cats as cats
import datasource.data_source as dsrc
import datasource.stype as styp

TIME_SERIES = dsrc.TIME_SERIES

SUCCESS = 0
API_EXISTS = -1
API_DOESNT_EXIST = -2
INVALID_STYPE = -3
INVALID_CAT_CODE = -4

API_COLLECT = 'APIs'

# API fields
API_ID = 'API_ID'
API_NM = 'name'
CAT_CODE = cats.CAT_CODE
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
DOMAIN_TYPE = 'domain_type'
DROP = 'drop'
RENAME = 'rename'
PARAMS = 'params'
SUBSET = 'APIsubset'
IS_SUBSET_MBR = 1  # marks API a member of an API subset


# In the future, maybe we handle this differently.
db_nm = dbc.setup_connection(dbc.API_DB)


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
                CAT_CODE: api[CAT_CODE]
            }
        )
    return ret


def fetch_API(api_id: str):
    """
    Fetch one API by id.
    """
    return dbc.fetch_one(db_nm, API_COLLECT,
                         filters={API_ID: api_id})


def API_list_to_API_dict(API_list):
    """
    Given a list of APIs, convert it to a dict of APIs,
    with API_ID as the key.
    This is for backwards compatibility, and should go away.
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


def create_api(api_id: str, **kwargs):
    """
    Creates a new API.

    If an API already has the given code, return API_EXISTS.
    Otherwise, return SUCCESS
    """
    lg.log_debug(f'{kwargs=}')
    if API_exists(api_id):
        return API_EXISTS
    elif not styp.is_valid_stype(kwargs[STYPE]):
        return INVALID_STYPE
    # elif not cats.cat_exists(kwargs[CAT_CODE]):
    #    lg.log_debug('Returning INVALID_CAT_CODE for {kwargs[CAT_CODE]=}')
    #    return INVALID_CAT_CODE
    else:
        doc = {API_ID: api_id}
        doc.update(kwargs)
        dbc.insert_doc(db_nm, API_COLLECT, doc)
    return SUCCESS


def asmbl_api_doc(  # noqa CFQ002
        name: str,
        stype_str: str,
        series_id: str,
        cat_code: str,
        domain_type: str,
        col_hdr_path,
        col_hdr_kind,
        data_path,
        data_kind,
        url,
        cols: dict,
        params: dict,
        cite=None,
        descr=None
):
    """
    Assembles an API document for insertion.
    API_ID is not included in assembly.
    This is radically incomplete at the moment: it works for FRED APIs,
    But questionably for any others.
    """

    ret = {
        ACTIVE: True,
        API_NM: name,
        # we'll have to decide on these values better:
        SUBSET: {'KouKou': 1, 'SFA': 1, 'Africa': 0, 'Test': 1},
        CAT_CODE: cat_code,
        DTYPE: TIME_SERIES,
        STYPE: stype_str,
        COL_HDR_PATH: [col_hdr_path],
        COL_HDR_KIND: col_hdr_kind,
        DATA_PATH: [data_path],
        DATA_KIND: data_kind,
        URL: url,
        COLS: cols,
        PARAMS: params,
        CITE: cite,
        DESCR: descr,
    }
    if domain_type:
        # this hardcode to 0 sucks, but not sure what to do
        # at the moment!
        ret[COLS][0][DOMAIN_TYPE] = domain_type
    return ret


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
    ret = create_api(
        TEST_API_ID,
        **TEST_API_FLDS
    )
    # If we try to insert an API that already exists while testing,
    # that is definitly an error that should break the test.
    if ret == API_EXISTS:
        raise Exception(f"An API with id (id={TEST_API_ID}) already exists!")
    return TEST_API_ID
