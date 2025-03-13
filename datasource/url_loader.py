"""
Loader class for data that comes from URLs.
"""
import json
from http.client import OK

import requests
from requests.models import Response

from common.custom_resp import custom_resp
import backendcore.common.valid as vld

import data.data_fmts as dfmts

# local names from data_fmts:
JSON = dfmts.JSON
FORMAT = dfmts.FORMAT

# for API calls:
METHOD = 'method'
HEADERS = 'headers'
PAYLOAD = 'payload'
PARAMS = 'params'
GET = 'GET'
POST = 'POST'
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

    def load(self, datasource, mock=False):
        """
        The loader for data that comes from a URL.
        """
        resp = make_data_req(datasource, mock=mock)
        resp.raise_for_status()
        if datasource.get_format() == JSON:
            return resp.json()
        else:
            return resp.text


def make_data_req(datasource, mock=False) -> Response:
    """
    Make an API request.
    If `mock` is set to "True", then no external call will be made and
    a stock response will be given.
    """
    if mock:
        return custom_resp(MOCK_RESP_DATA)
    url = build_full_url(datasource)
    payload = _get_payload(datasource)
    load_json = datasource.get_json()
    headers = datasource.get_headers()
    method = datasource.get_method()
    return requests.request(
        method=method,
        url=url,
        headers=headers,
        data=payload,
        json=load_json)


def _get_payload(datasource):
    payload = datasource.get_payload()
    if payload:
        return json.dumps(payload)
    else:
        return None


def build_full_url(datasource, exclude=None) -> str:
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


def get_footnotes_url(datasource, exclude=None) -> str:
    """
    For some types of datasources, we don't want the queried url to be the same
    as the footnotes url. This can be due to the queried url requiring a post
    request, thus a simple hyperlink won't be valid.
    """
    method = datasource.get_method()
    if method == POST:
        return None
    else:
        return build_full_url(datasource, exclude)
