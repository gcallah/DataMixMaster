# Copyright 2020 API MixMaster LLC. All rights reserved.
"""
This module contains the code involved in fetching from a URL.
"""
import json
import os
from http.client import OK

from typing import Tuple

import requests
from requests.models import Response

import common.params as prms
from exceptions.exceptions import APINotFoundError, InactiveAPIError
from datasource.data_fmts import JSON
import datasource.data_source_repo as dsrc_repo

# our API fields
from common.str_utils import is_true
from common.custom_resp import custom_resp

ACTIVE = 'active'
METHOD = 'method'
HEADERS = 'headers'
PAYLOAD = 'payload'
PARAMS = 'params'
URL = 'url'
VAR_PARAMS = 'variable_params'

# other constants
GET = 'GET'

# constants to be used for tests only
MOCK_REQ = 'MOCK_REQ'
MOCK_RESP_CODE = OK
MOCK_RESP_DATA = {"observations": [
                {"date": "2020-01-01",
                 "col1": 1,
                 "col2": 2
                 },
                {"date": "2020-02-01",
                 "col1": 3,
                 "col2": 4
                 }
            ]}

# disallows inactive APIs from being called
USE_INACT_APIS_STR = 'USE_INACT_APIS'
USE_INACT_APIS = is_true(os.getenv(USE_INACT_APIS_STR, 'False'))


def fetch_data(api_id: str, api_info={}) -> Tuple[dict, Response]:
    """
    Sends a request to the specified API.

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
    if not api_info:
        api = get_api(api_id)
    return api, _req(api)


def get_api_data(api_id, fmt=JSON):
    """
    So we can examine an API's return in Swagger, etc.
    """
    (api, req) = fetch_data(api_id)
    if fmt == JSON:
        return req.json()
    else:
        # if not JSON, the best response seems to be `text`
        return req.text


def get_api(api_id: str) -> dict:
    """
    Get the API info.

    Parameters
    ----------
    api_id: int
        The id of the API.

    Returns
    -------
    api_info : dict
        The API information.
    """
    api_info = dsrc_repo.get_data_source(api_id)
    _validate_API(api_info, api_id)
    return api_info


def _req(api) -> Response:
    """
    Make an API request.

    If MOCK_REQ is set to "True", then no external call will be made and
    a stock response will be given.
    """
    if is_true(prms.get_prop(MOCK_REQ, "False")):
        return custom_resp(MOCK_RESP_DATA)
    return requests.request(
        method=api.get(METHOD, GET),
        url=_bld_url(api),
        headers=api.get(HEADERS),
        data=json.dumps(api.get(PAYLOAD)))


def _validate_API(api: dict, api_id: str):
    """
    Validate that this API exists and is active.
    """
    if not api:
        raise APINotFoundError(f"No API found with id = {api_id}.")
    if not USE_INACT_APIS and not api[ACTIVE]:
        raise InactiveAPIError(f"API (id = {api_id}) is not active.")


def _bld_url(api: dict) -> str:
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
    _sub_var_params(api)
    params = api.get(PARAMS, None)
    url = api[URL]
    if not params:
        return url
    url += '?'
    for k, v in params.items():
        url += f'&{k}={v}'
    return url


def _sub_var_params(api: dict):
    """
    Substitute variable_params and insert them into the api params.
    """
    for key in api.get(VAR_PARAMS, []):
        default = api[VAR_PARAMS][key]
        val = prms.get_prop(key, default)
        if PARAMS not in api:
            api[PARAMS] = dict()
        api[PARAMS][key] = val
