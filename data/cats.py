"""
This is our interface to our categories data.
"""
import common.api_consts as apic
import data.db_connect as dbc

SUCCESS = 0
CAT_EXISTS = -1
CAT_DOESNT_EXIST = -2

CAT_COLLECT = 'categories'
CAT_CODE = apic.CAT_CODE
CAT_NM = 'cat_name'

A_KNOWN_CAT_CODE = 'MACRO'


def fetch_cat(code: str):
    """
    Category codes must be unique in our db, so we can fetch a unique
    record based on just the code.
    """
    db_nm = dbc.setup_connection(dbc.API_DB)
    return dbc.fetch_one(db_nm, CAT_COLLECT,
                         filters={CAT_CODE: code})


def cat_as_dict(cat):
    return {CAT_CODE: cat[CAT_CODE],
            CAT_NM: cat[CAT_NM]}


def fetch_cats():
    """
    Fetch all categories: returns a list.
    """
    db_nm = dbc.setup_connection(dbc.API_DB)
    raw_cat_list = dbc.fetch_all(db_nm, CAT_COLLECT,
                                 sort=dbc.ASC, sort_fld=CAT_NM)
    filt_cat_list = []
    for cat in raw_cat_list:
        filt_cat_list.append(cat_as_dict(cat))
    return filt_cat_list


def fetch_cats_as_dict():
    """
    Sometimes it is more convenient to have a dictionary
    than a list!
    """
    cat_list = fetch_cats()
    cat_dict = {}
    for cat in cat_list:
        cat_dict[cat[CAT_CODE]] = cat[CAT_NM]
    return cat_dict


def create_cat(code: str, nm: str):
    """
    Creates a new category.

    If a category already has the given code, return CAT_EXISTS.
    Otherwise, return SUCCESS
    """
    db_nm = dbc.setup_connection(dbc.API_DB)
    if cat_exists(code):
        return CAT_EXISTS
    else:
        return dbc.insert_doc(db_nm, CAT_COLLECT, {CAT_CODE: code, CAT_NM: nm})


def del_cat(code: str):
    """
    Deletes a category.
    If the category code doesn't exist,
        return CAT_DOESNT_EXIST.
    Otherwise, return SUCCESS
    """
    db_nm = dbc.setup_connection(dbc.API_DB)
    if not cat_exists(code):
        return CAT_DOESNT_EXIST
    else:
        dbc.del_one(db_nm, CAT_COLLECT, {CAT_CODE: code})
        return SUCCESS


def cat_exists(code: str):
    """
    Is a category with this code already in the category DB?
    Returns True if so, else False.
    """
    return fetch_cat(code) is not None
