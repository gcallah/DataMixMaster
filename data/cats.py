"""
This is our interface to our categories data.
"""
import data.db_connect as dbc


db_nm = dbc.use_testDB('apiDB')
CAT_COLLECT = 'categories'
CAT_CODE = 'cat_code'
CAT_NM = 'cat_nm'

dbc.connectDB()


def fetch_cats():
    """
    Fetch all categories: returns a list.
    """
    return dbc.fetch_all(db_nm, CAT_COLLECT)
