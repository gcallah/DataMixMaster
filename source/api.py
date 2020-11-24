# Copyright © 2020 API MixMaster LLC. All rights reserved.
"""
This module contains the code involved in fetching from an API.
"""
import json
import os
from propargs.propargs import get_prop
from typing import Tuple

import requests
from requests.models import Response

from source.exceptions import APINotFoundException, InactiveAPIException

METHOD = 'method'
GET = 'GET'
HEADERS = 'headers'
PAYLOAD = 'payload'
PARAMS = 'params'
URL = 'url'
VARIABLE_PARAMS = 'variable_params'

# This should be in env var, but we set a default just in case:
api_data = os.getenv("API_DATA", default="../data/APIs.json")


def call(api_id: str) -> Tuple[dict, Response]:
    """Sends a request to the specified API.

    Parameters
    ----------
    api_id : str
        The id of the API to call.

    Returns
    -------
    api : dict
        The API from the DB.
    response : requests.models.Response
        The API call's response.
    """
    api = get_api(api_id)

    _substitute_variable_params(api)

    method = api.get(METHOD, GET)
    url = bld_url(api)
    headers = api.get(HEADERS)
    data = json.dumps(api.get(PAYLOAD))

    return api, requests.request(method, url, headers=headers, data=data)


def get_api(api_id: str) -> dict:
    """
    Get the API from the DB.

    Parameters
    ----------
    api_id: int
        The id of the API in the DB.

    Returns
    -------
    api : dict
        The API object from the DB.
    """
    # we could keep apis_db open I believe...
    apis_db = load_db()
    api = apis_db.get(api_id)

    if not api:
        raise APINotFoundException(f"No API found with id = {api_id}.")

    if not api['active']:
        raise InactiveAPIException(f"API (id = {api_id}) is not active.")

    return api


def load_db() -> dict:
    """
    Loads and returns all the APIs in the DB.

    Returns
    -------
    apis_db : dict
        All the APIs in the DB.
    """
    file = open(api_data, "r")
    return json.loads(file.read())


def _substitute_variable_params(api):
    """
    Substitute variable_params and insert them into the api params.
    """
    for key in api.get(VARIABLE_PARAMS, []):
        default = api[VARIABLE_PARAMS][key]
        val = get_prop(key, default)
        if PARAMS not in api:
            api[PARAMS] = dict()
        api[PARAMS][key] = val


def bld_url(api: dict) -> str:
    """
    Build the URL for the API.

    Parameters
    ----------
    api : dict
        The API to be called.

    Returns
    -------
    url : str
        The URL to be called, complete with query string.
    """
    params = api.get(PARAMS, None)
    url = api[URL]

    if not params:
        return url

    url += "?"
    for k, v in params.items():
        url += f"&{k}={v}"

    return url
