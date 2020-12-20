# Copyright © 2020 API MixMaster LLC. All rights reserved.

"""
This module will encapsulate the interface to our api database.
"""
import json
import os

# This should be in env var, but we set a default just in case:
def_api_data = os.getenv("API_DATA", default="../data/APIs.json")


def get_APIs(db=def_api_data) -> dict:
    """
    Loads and returns all the APIs in the DB.

    Returns
    -------
    apis_db : dict
        All the APIs in the DB.
    """
    try:
        file = open(db, "r")
        return json.loads(file.read())
    except FileNotFoundError:  # noqa: F821
        return {"Error": "API file not found"}


def get_active_APIs(db=def_api_data):
    """
    Return all APIs available in our database that are active.
    """
    apis = get_APIs(db)
    return {id_: api for id_, api in apis.items() if api.get('active')}
