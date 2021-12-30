"""
This is our interface to our categories data.
"""
import os
import data.db_connect as dbc


db_nm = dbc.get_db_variant('apiDB')
API_COLLECT = 'APIs'
API_ID = 'API_ID'

USE_MONGO = os.environ.get('USE_MONGO', False)

if USE_MONGO:
    dbc.connectDB()


def fetch_APIs():
    """
    Fetch all categories: returns a list.
    """
    return dbc.fetch_all(db_nm, API_COLLECT)


def fetch_APIs_as_dict():
    """
    For backwards compatibility, we provide a way to
    fetch categories so they come back as they used to.
    """
    API_list = fetch_APIs()
    API_dict = {}
    for API in API_list:
        API_dict[API[API_ID]] = API
    print(API_dict)
    return API_dict
