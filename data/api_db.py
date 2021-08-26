# Copyright 2021 API Mixmaster LLC.
"""
Code to deal with our category database.
"""
import json
import pathlib
import os

CAT_KEY = 'cat'
TEST_CAT_KEY = 'MACRO'
NONSENSE_CAT_KEY = 'WACKY!'

KOUKOU_DIR = pathlib.Path(os.getenv('KOUKOU_HOME', '.'))
DATA_DIR = KOUKOU_DIR / 'data'
API_DB = 'APIs.json'
API_PATH = DATA_DIR / API_DB
CAT_DB = 'categories.json'
CAT_PATH = DATA_DIR / CAT_DB


def load_table(which_table):
    """
    A loader for all other functions in this module.
    This should be made generic across all JSON DBs.
    """
    with open(which_table, 'r') as fh:
        return json.load(fh)


def get_cats() -> dict:
    """
    Return the category database as a dictionary.
    """
    return load_table(CAT_PATH)


def get_apis(active_only=True) -> dict:
    """
    Return a dict of all APIs -- default is all ACTIVE APIs.
    """
    api_data = load_table(API_PATH)
    if not active_only:
        return api_data
    else:
        return {id_: api for id_, api in api_data.items() if api['active']}


def get_apis_by_cat(cat_code) -> list:
    """
    Return a list of all APIs in a given category.
    Q: Is there a reason we should return a dict instead?
    """
    api_data = load_table(API_PATH)
    apis = []
    for api_id, api_details in api_data.items():
        if CAT_KEY in api_details:
            if api_details[CAT_KEY] == cat_code:
                apis.append((api_id, api_details))
    return apis
