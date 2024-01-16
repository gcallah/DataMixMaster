"""
Loader class for data that comes from URLs.
"""
import json
from http.client import OK

import requests
from requests.models import Response

import common.params as prms
from common.custom_resp import custom_resp
import common.custom_validators as vld

import data.data_fmts as dfmts

# local names from data_fmts:
JSON = dfmts.JSON
FORMAT = dfmts.FORMAT

# for API calls:
METHOD = 'method'
HEADERS = 'headers'
PAYLOAD = 'payload'
PARAMS = 'params'
URL = 'url'
VAR_PARAMS = 'variable_params'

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


class UrlLoader():
    """
    A data source will HAVE-A loader: this is one possible loader.
    url -- duh! NOT an optional parameter for a URLSource.
    """
    def __init__(self, url):
        if url and not vld.is_valid_url(url):
            raise ValueError(f'Invalid URL: {url=}')

    def to_json(self):
        # Just return the class name.
        return type(self).__name__

    def load(self, api_info, mock=False):
        """
        The loader for data that comes from a URL.
        """
        req = make_data_req(api_info, mock=mock)
        if api_info.get(FORMAT, JSON) == JSON:
            return req.json()
        else:
            return req.text


def make_data_req(api_info: dict, mock=False) -> Response:
    """
    Make an API request.
    `api_info` should be the json of a data source.
    If `mock` is set to "True", then no external call will be made and
    a stock response will be given.
    """
    if mock:
        return custom_resp(MOCK_RESP_DATA)
    url = build_full_url(api_info)
    headers = api_info.get(HEADERS)
    payload = _get_payload(api_info)
    method = api_info.get(METHOD, 'GET')
    return requests.request(
        method=method,
        url=url,
        headers=headers,
        data=payload)


def _get_payload(api_info):
    if PAYLOAD in api_info:
        return json.dumps(api_info.get(PAYLOAD))
    else:
        return None


def build_full_url(api_info: dict, exclude=None) -> str:
    """
    Build the URL for the API, from the stored URL plus possible parameters.

    Parameters
    ----------
    api_info: dict
        Info about the API to be called.
    exclude: When putting this out to users, we may need to exclude something
    like our API key.

    Returns
    -------
    url: str
        The URL to be called, complete with query string.
    """
    url = api_info.get(URL)
    if not url:
        raise ValueError("In build_full_url, url is empty")
    _sub_var_params(api_info)
    params = api_info.get(PARAMS, None)
    if params:
        if exclude and exclude in params:
            del params[exclude]
    if params:  # do we still have params after exclude?
        url += '?'
        for k, v in params.items():
            url += f'&{k}={v}'
    return url


def build_full_url_new(datasource, exclude=None) -> str:
    """
    Build the URL for the API, from the stored URL plus possible parameters.

    Parameters
    ----------
    datasource: DataSource class object
        The entirety of the datasource with the API about to be called.
    exclude: When putting this out to users, we may need to exclude something
    like our API key.

    Returns
    -------
    url: str
        The URL to be called, complete with query string.
    """
    url = datasource.get_url()
    if not url:
        raise ValueError("In build_full_url, url is empty")
    params = datasource.get_params()
    if params:
        if exclude and exclude in params:
            del params[exclude]
    if params:  # do we still have params after exclude?
        url += '?'
        for k, v in params.items():
            url += f'&{k}={v}'
    return url


def _sub_var_params(api_info: dict):
    """
    Substitute variable_params and insert them into the api_info params.
    """
    for key in api_info.get(VAR_PARAMS, []):
        default = api_info[VAR_PARAMS][key]
        val = prms.get_prop(key, default)
        if PARAMS not in api_info:
            api_info[PARAMS] = dict()
        api_info[PARAMS][key] = val
