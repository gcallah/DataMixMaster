"""
This file contains the code involved in fetching from an API.
"""
import json
import os
import requests

from source.exceptions import APINotFoundException, InactiveAPIException

METHOD = 'method'
GET = 'GET'
HEADERS = 'headers'
PAYLOAD = 'payload'
PARAMS = 'params'
URL = 'url'

# This should be in env var, but we set a default just in case:
api_data = os.getenv("API_DATA", default="../data/APIs.json")


def call(api_id):
    api = get_api(api_id)

    method = api.get(METHOD, GET)
    url = bld_url(api)
    headers = api.get(HEADERS)
    data = json.dumps(api.get(PAYLOAD))

    return api, requests.request(method, url, headers=headers, data=data)


def get_api(api_id: int) -> dict:
    # we could keep apis_db open I believe...
    apis_db = load_db()
    api = apis_db.get(str(api_id))

    if not api:
        raise APINotFoundException(f"No API found with id = {api_id}.")

    if not api['active']:
        raise InactiveAPIException(f"API (id = {api_id}) is not active.")

    return api


def load_db():
    file = open(api_data, "r")
    return json.loads(file.read())


def bld_url(api):
    """
    Build URL
    """
    params = api.get(PARAMS, None)
    url = api[URL]

    if not params:
        return url

    url += "?"
    for k, v in params.items():
        url += f"&{k}={v}"

    return url
