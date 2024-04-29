"""
This is our interface to our categories data.
"""
# from functools import wraps

import backendcore.data.db_connect as dbc

import common.api_consts as apic

# from data.collection import DataCollection
from data.collection import needs_collection

API_DB = dbc.API_DB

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

cat_collect = None
CAT_COLLECT_NM = 'cat_collect'

# A special global for this query.
choices_by_fact = None


def needs_cat_collection(fn):
    """
    Should be used to decorate any function that uses datacollection methods.
    """
    return needs_collection(fn, globals(), CAT_COLLECT_NM, API_DB, CAT_COLLECT,
                            key_fld=CAT_CODE, sort_fld=CAT_NM)


@needs_cat_collection
def clear_cache():
    global cat_collect
    return cat_collect.clear_cache()


@needs_cat_collection
def fetch_list():
    """
    Fetch all categories: returns a list.
    """
    global cat_collect
    return cat_collect.fetch_list()


@needs_cat_collection
def fetch_dict():
    """
    Sometimes it is more convenient to have a dictionary than a list!
    """
    global cat_collect
    return cat_collect.fetch_dict()


@needs_cat_collection
def get_choices() -> dict:
    """
    For pick lists.
    """
    global cat_collect
    return cat_collect.get_choices()


def get_choices_by_fact() -> dict:
    """
    This one is a little different than most get_choices, since
    it is organized by factor. So we can't use query.py's get_choices.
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


@needs_cat_collection
def fetch_by_key(cat_code: str):
    """
    Get a single entry by cat_code.
    """
    global cat_collect
    return cat_collect.fetch_by_key(cat_code)


def fetch_by_code(cat_code: str):
    """
    Deprecated: use `fetch_by_key` instead.
    """
    return fetch_by_key(cat_code)


@needs_cat_collection
def exists(cat_code: str):
    """
    Is a category with this code already in the category DB?
    Returns True if so, else False.
    """
    global cat_collect
    return cat_collect.exists(cat_code)


def cat_exists(code: str):
    """
    For backwards compatibility.
    """
    return exists(code)


@needs_cat_collection
def add(code: str, nm: str, factors: list):
    """
    Creates a new category.
    """
    global cat_collect
    new_cat = {CAT_CODE: code,
               CAT_NM: nm,
               FACTORS: factors}
    return cat_collect.add(new_cat)


@needs_cat_collection
def delete(code: str):
    """
    Deletes a category.
    """
    global cat_collect
    print(f'{cat_collect=}')
    print(f'{globals().get("cat_collect")=}')
    return cat_collect.delete(code)


def main():
    # print(f'{get_choices_by_fact()=}')
    # print(f'{get_choices()=}')
    # print(f'{fetch_list()=}')
    print(f'{fetch_dict()=}')


if __name__ == '__main__':
    main()
