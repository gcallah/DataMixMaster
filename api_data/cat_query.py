"""
This is our interface to our categories data.
"""
from copy import deepcopy

import common.api_consts as apic
import data.db_connect as dbc

SUCCESS = 0
CAT_EXISTS = -1
CAT_DOESNT_EXIST = -2

CAT_COLLECT = 'categories'
CAT_CODE = apic.CAT_CODE
CAT_NM = 'cat_name'

A_KNOWN_CAT_CODE = 'MACRO'

cat_list = None
cat_dict = None


def cat_as_dict(cat):
    return {CAT_CODE: cat[CAT_CODE],
            CAT_NM: cat[CAT_NM]}


def fetch_list():
    """
    Fetch all categories: returns a list.
    """
    global cat_list
    if not cat_list:
        db_nm = dbc.setup_connection(dbc.API_DB)
        cat_list = dbc.fetch_all(db_nm, CAT_COLLECT, no_id=True,
                                 sort=dbc.ASC, sort_fld=CAT_NM)
    return deepcopy(cat_list)


def fetch_dict():
    """
    Sometimes it is more convenient to have a dictionary
    than a list!
    """
    global cat_dict
    if not cat_dict:
        cat_list = fetch_list()
        cat_dict = {}
        for cat in cat_list:
            cat_dict[cat[CAT_CODE]] = cat[CAT_NM]
    return deepcopy(cat_dict)


def get_choices():
    """
    Here the choices just ARE the dict.
    """
    return fetch_dict()


def fetch_by_code(code: str):
    """
    Category codes must be unique in our db, so we can fetch a unique
    record based on just the code.
    """
    cat_dict = fetch_dict()
    return cat_dict.get(code)

def exists(code: str):
    """
    Is a category with this code already in the category DB?
    Returns True if so, else False.
    """
    return fetch_by_code(code) is not None


def cat_exists(code: str):
    """
    For backwards compatibility.
    """
    return exists(code) is not None


def clear_cache():
    global cat_list
    cat_list = None
    global cat_dict
    cat_dict = None


def add(code: str, nm: str):
    """
    Creates a new category.

    If a category already has the given code, return CAT_EXISTS.
    Otherwise, return SUCCESS
    """
    db_nm = dbc.setup_connection(dbc.API_DB)
    if cat_exists(code):
        return CAT_EXISTS
    else:
        ret = dbc.insert_doc(db_nm, CAT_COLLECT, {CAT_CODE: code, CAT_NM: nm})
        clear_cache()
        return ret


def delete(code: str):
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
        clear_cache()
        return SUCCESS
