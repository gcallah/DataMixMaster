"""
This is our interface to our categories data.
"""
import data.db_connect as dbc
import data.cats as cats

import common.log as lg

SUCCESS = 0
API_EXISTS = -1
API_DOESNT_EXIST = -2

db_nm = dbc.get_db_variant(dbc.API_DB)
API_COLLECT = 'APIs'
API_ID = 'API_ID'
ACTIVE = 'active'
SUBSET = 'APIsubset'
SUBSET_MBR = 1  # marks API a member of an API subset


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


def fetch_APIs(active_only: bool = True):
    """
    Fetch all APIs (both active and inactive): returns a list.
    """
    if active_only:
        return dbc.select(db_nm, API_COLLECT, filters={ACTIVE: True})
    else:
        return dbc.fetch_all(db_nm, API_COLLECT)


def fetch_API(api_id: str):
    """
    Fetch one API by id.
    """
    return dbc.fetch_one(db_nm, API_COLLECT,
                         filters={API_ID: api_id})


def fetch_APIs_as_dict() -> dict:
    """
    For backwards compatibility, we provide a way to
    fetch APIs so they come back as they used to.
    """
    API_list = fetch_APIs()
    return API_list_to_API_dict(API_list)


def fetch_APIs_by_cat(cat: str, active_only: bool = True) -> dict:
    """
    Fetch all APIs for one category.
    """
    return dbc.select(db_nm, API_COLLECT, {cats.CAT_CODE: cat})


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
        {SUBSET: {subset_nm: SUBSET_MBR}}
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

A_KNOWN_SUBSET = 'KouKou'
TEST_API_ID = '1'


def create_test_api():
    """
    Inserts an API into our database. Returns the API's id.
    """
    ret = create_api(
        TEST_API_ID,
        **{
            cats.CAT_CODE: cats.A_KNOWN_CAT_CODE,
            ACTIVE: True,
            SUBSET: {A_KNOWN_SUBSET: SUBSET_MBR},
        }
    )
    # If we try to insert an API that already exists while testing,
    # that is definitly an error that should break the test.
    if ret == API_EXISTS:
        raise Exception("An API with id (id={TEST_API_ID}) already exists!")
    return TEST_API_ID
