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
JSON_DB_DIR = KOUKOU_DIR / 'data' / 'json_db'
API_DB = 'APIs.json'
API_PATH = JSON_DB_DIR / API_DB
CAT_DB = 'categories.json'
CAT_PATH = JSON_DB_DIR / CAT_DB

# API fields
ACTIVE = 'active'
NAME = 'name'
DESCR = 'descr'
CAT = 'cat'
DTYPE = 'dtype'
STYPE = 'stype'
URL = 'url'
COL_HDR_PATH = 'col_hdr_path'
COL_HDR_KIND = 'col_hdr_kind'
DATA_PATH = 'data_path'
DATA_KIND = 'data_kind'
COLS = 'cols'
DOMAIN_TYPE = 'domain_type'
DROP = 'drop'
RENAME = 'rename'
TIME_SERIES = 'time series'
PARAMS = 'params'

JSON_INDENT = 4


def load_table(which_table) -> dict:
    """
    A loader for all other functions in this module.
    This should be made generic across all JSON DBs.
    """
    with open(which_table, 'r') as fh:
        return json.load(fh)


def _overwrite_table(which_table, contents: str):
    """
    Overwrites the table with a new one.
    """
    with open(which_table, 'w') as fh:
        fh.write(contents)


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


def add_api(new_api: dict):
    """
    Add an API to the DB.

    *** IN DEVELOPMENT - NOT PROD READY ***
    """
    api_data = load_table(API_PATH)
    _add_api(api_data, new_api)
    _overwrite_table(API_PATH, json.dumps(api_data, indent=JSON_INDENT))


def _add_api(api_data: dict, new_api: dict):
    api_data[_next_api_id(api_data)] = new_api


def _next_api_id(api_data) -> str:
    """
    Returns an unused API id.
    """
    next_id = max([int(api_id) for api_id in api_data]) + 1
    return str(next_id)


def get_apis_by_cat(cat_code) -> dict:
    """
    Return a dict of all APIs in a given category.
    """
    api_data = load_table(API_PATH)
    apis = {}
    for api_id, api_details in api_data.items():
        if CAT_KEY in api_details:
            if api_details[CAT_KEY] == cat_code:
                apis[api_id] = api_details
    return apis
