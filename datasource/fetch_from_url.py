# Copyright 2020 API MixMaster LLC. All rights reserved.
"""
This module contains the code involved in fetching from a URL.
"""

from typing import Tuple

from requests.models import Response

from exceptions.exceptions import APINotFoundError
from datasource.data_fmts import JSON
import datasource.data_source as dsrc
import datasource.data_source_repo as dsrc_repo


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
    return api, dsrc.make_data_req(api)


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
    if not api_info:
        raise APINotFoundError(f"No API found with id = {api_id}.")
    return api_info
