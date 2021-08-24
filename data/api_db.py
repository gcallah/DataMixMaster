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

DATA_DIR = pathlib.Path(os.getenv('DATA_DIR', '.'))
API_DB = 'APIs.json'
API_PATH = DATA_DIR / API_DB
CAT_DB = 'categories.json'
CAT_PATH = DATA_DIR / CAT_DB


def load_db(which_db):
    """
    A loader for all other functions in this module.
    This should be made generic across all JSON DBs.
    """
    with open(which_db, 'r') as fh:
        return json.load(fh)


def get_cats():
    """
    Return the category database as a dictionary.
    """
    return load_db(CAT_PATH)


def get_apis_by_cat(cat_code):
    """
    Get all APIs in a given category.
    """
    apis = []
    api_db = load_db(API_PATH)
    for api_id, api_details in api_db.items():
        if CAT_KEY in api_details:
            if api_details[CAT_KEY] == cat_code:
                apis.append((api_id, api_details))
    return apis
