"""
This is our interface to our categories data.
"""
from copy import deepcopy

import common.api_consts as apic

import data.query as qry
import backendcore.data.db_connect as dbc

SUCCESS = 0
CAT_EXISTS = -1
CAT_DOESNT_EXIST = -2

CAT_COLLECT = 'categories'
CAT_CODE = apic.CAT_CODE
CAT_NM = 'cat_name'
FACTORS = 'factors'

# now that we have modified our tests to be able to run against
# an empty DB, we should gradually eliminate A_KNOWN_CAT_CODE.
A_KNOWN_CAT_CODE = 'MACRO'

cat_list = None
cat_dict = None
choices_by_fact = None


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
    Sometimes it is more convenient to have a dictionary than a list!
    """
    global cat_dict
    if not cat_dict:
        cat_dict = qry.list_to_dict(CAT_CODE, fetch_list())
    return deepcopy(cat_dict)


def get_choices():
    """
    For pick lists.
    """
    return qry.get_choices(fetch_list(), CAT_CODE, CAT_NM)


def get_choices_by_fact() -> dict:
    """
    This one is a little different than most get_choices, since
    it is organized by state. So we can't use query.py's get_choices.
    """
    global choices_by_fact
    if not choices_by_fact:
        choices_by_fact = {}
        cats = fetch_list()
        for cat in cats:
            facts = cat.get(FACTORS, [])
            for fact in facts:
                if fact not in choices_by_fact:
                    choices_by_fact[fact] = {}
                choices_by_fact[fact][cat[CAT_CODE]] = cat[CAT_NM]
    return choices_by_fact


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
    return exists(code)


def clear_cache():
    global cat_list
    cat_list = None
    global cat_dict
    cat_dict = None


def add(code: str, nm: str, factors: list):
    """
    Creates a new category.

    If a category already has the given code, return CAT_EXISTS.
    Otherwise, return SUCCESS
    """
    db_nm = dbc.setup_connection(dbc.API_DB)
    if exists(code):
        return CAT_EXISTS
    else:
        ret = dbc.insert_doc(db_nm, CAT_COLLECT,
                             {CAT_CODE: code,
                              CAT_NM: nm,
                              FACTORS: factors})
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
    if not exists(code):
        return CAT_DOESNT_EXIST
    else:
        dbc.del_one(db_nm, CAT_COLLECT, {CAT_CODE: code})
        clear_cache()
        return SUCCESS


def main():
    # print(f'{get_choices_by_fact()=}')
    # print(f'{get_choices()=}')
    # print(f'{fetch_list()=}')
    print(f'{fetch_dict()=}')


if __name__ == '__main__':
    main()
