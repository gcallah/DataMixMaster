"""
This is our interface to our categories data.
"""
import data.db_connect as dbc
import common.log as lg

SUCCESS = 0
CAT_EXISTS = -1
CAT_DOESNT_EXIST = -2

CAT_COLLECT = 'categories'
CAT_CODE = 'cat_code'
CAT_NM = 'cat_name'

A_KNOWN_CAT_CODE = 'MACRO'


# In the future, maybe we handle this differently.
db_nm = dbc.setup_connection(dbc.API_DB)


def fetch_cat(code: str):
    """
    Category codes must be unique in our db, so we can fetch a unique
    record based on just the code.
    """
    return dbc.fetch_one(db_nm, CAT_COLLECT,
                         filters={CAT_CODE: code})


def create_cat_rec(cat_code, cat_nm):
    return {CAT_CODE: cat_code, CAT_NM: cat_nm}


def fetch_cats():
    """
    Fetch all categories: returns a list.
    """
    raw_cat_list = dbc.fetch_all(db_nm, CAT_COLLECT,
                                 sort=dbc.ASC, sort_fld=CAT_NM)
    filt_cat_list = []
    for cat in raw_cat_list:
        filt_cat_list.append(create_cat_rec(cat[CAT_CODE], cat[CAT_NM]))
    return filt_cat_list


def fetch_cats_as_dict():
    """
    For backwards compatibility, we provide a way to
    fetch categories so they come back as they used to.
    """
    cat_list = fetch_cats()
    cat_dict = {}
    for cat in cat_list:
        cat_dict[cat[CAT_CODE]] = cat[CAT_NM]
    lg.log_debug(cat_dict)
    return cat_dict


def create_cat(code: str, nm: str):
    """
    Creates a new category.

    If a category already has the given code, return CAT_EXISTS.
    Otherwise, return SUCCESS
    """
    if cat_exists(code):
        return CAT_EXISTS
    else:
        dbc.insert_doc(db_nm, CAT_COLLECT,
                       {CAT_CODE: code,
                        CAT_NM: nm})
        return SUCCESS


def del_cat(code: str):
    """
    Deletes a category.
    If the category code doesn't exist,
        return CAT_DOESNT_EXIST.
    Otherwise, return SUCCESS
    """
    if not cat_exists(code):
        return CAT_DOESNT_EXIST
    else:
        dbc.del_one(db_nm, CAT_COLLECT,
                    {CAT_CODE: code})
        return SUCCESS


def cat_exists(code: str):
    """
    Is a category with this code already in the category DB?
    Returns True if so, else False.
    """
    return fetch_cat(code) is not None
