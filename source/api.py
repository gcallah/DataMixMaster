# Copyright © 2020 API MixMaster LLC. All rights reserved.
"""
This module contains the code involved in fetching from an API.
"""
import json
from http.client import OK

from propargs.propargs import get_prop
from typing import Tuple

import requests
from requests.models import Response

from source.exceptions import APINotFoundException, InactiveAPIException
from source.api_db import get_APIs

# our API fields
from source.str_utils import is_true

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
MOCK_RESP_DATA = bytes(json.dumps(
            {"observations": [
                {"date": "2020-01-01",
                 "col1": 1,
                 "col2": 2
                 },
                {"date": "2020-02-01",
                 "col1": 3,
                 "col2": 4
                 }
            ]}
        ), 'UTF-8')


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

    return api, _req(api)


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
    api = get_APIs().get(api_id)

    _validate_API(api, api_id)

    return api


def _req(api) -> Response:
    """
    Make an API request.

    If MOCK_REQ is set to "True", then no external call will be made and
    a stock response will be given.
    """
    if is_true(get_prop(MOCK_REQ, "False")):
        return _mk_test_resp()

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
        raise APINotFoundException(f"No API found with id = {api_id}.")

    if not api[ACTIVE]:
        raise InactiveAPIException(f"API (id = {api_id}) is not active.")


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
        val = get_prop(key, default)
        if PARAMS not in api:
            api[PARAMS] = dict()

        api[PARAMS][key] = val


def _mk_test_resp():
    """
    Make a default response for tests.
    """
    resp = Response()
    resp.status_code = MOCK_RESP_CODE
    resp._content = MOCK_RESP_DATA
    return resp
