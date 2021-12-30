"""
This is our interface to our categories data.
"""
import data.db_connect as dbc

db_nm = dbc.get_db_variant(dbc.API_DB)
API_COLLECT = 'APIs'
API_ID = 'API_ID'
CAT = 'cat'

if dbc.USE_MONGO:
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


def fetch_APIs():
    """
    Fetch all APIs: returns a list.
    """
    return dbc.fetch_all(db_nm, API_COLLECT)


def fetch_APIs_as_dict():
    """
    For backwards compatibility, we provide a way to
    fetch APIs so they come back as they used to.
    """
    API_list = fetch_APIs()
    API_dict = API_list_to_API_dict(API_list)
    print(API_dict)
    return API_dict


def fetch_APIs_by_cat(cat: str) -> dict:
    API_list = dbc.select(db_nm, API_COLLECT, {CAT: cat})
    API_dict = API_list_to_API_dict(API_list)
    return API_dict
