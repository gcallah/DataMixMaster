"""
This is our interface to our categories data.
"""
import data.db_connect as dbc

SUCCESS = 0

db_nm = dbc.get_db_variant(dbc.API_DB)
CAT_COLLECT = 'categories'
CAT_CODE = 'cat_code'
CAT_NM = 'cat_name'

A_KNOWN_CAT_NM = 'MACRO'


if dbc.USE_MONGO:
    dbc.connectDB()


def fetch_cats():
    """
    Fetch all categories: returns a list.
    """
    return dbc.fetch_all(db_nm, CAT_COLLECT)


def fetch_cats_as_dict():
    """
    For backwards compatibility, we provide a way to
    fetch categories so they come back as they used to.
    """
    cat_list = fetch_cats()
    cat_dict = {}
    for cat in cat_list:
        cat_dict[cat[CAT_CODE]] = cat[CAT_NM]
    print(cat_dict)
    return cat_dict


def create_cat(code: str, nm: str):
    """
    Creates a new category.

    # TODO: Check if category exists - return error code if it does.
    """
    dbc.insert_doc(db_nm, CAT_COLLECT,
                   {CAT_CODE: code,
                    CAT_NM: nm})
    return SUCCESS
