import json
import os
import requests

api_data = os.getenv("API_DATA")

OK = 200
NOT_FOUND = 404

def call(api_id):
    api = get_api(api_id)

    if not api:
        return f"No api found with ID = {api_id}", NOT_FOUND

    method = api.get('method', 'GET')
    url = bld_url(api)
    headers = api.get('headers')
    data = json.dumps(api.get('payload'))

    resp = requests.request(method, url, headers=headers, data=data)

    return bld_resp(api, resp)


def get_api(api_id: int) -> dict():
    # we could keep apis_db open I believe...
    apis_db = load_db()
    return apis_db.get(str(api_id))


def load_db():
    file = open(api_data, "r")
    return json.loads(file.read())


def bld_url(api):
    """
    Build URL
    """
    params = api.get('params', None)
    url = api['url']

    if not params:
        return url

    url += "?"
    for k, v in params.items():
        url += f"&{k}={v}"

    return url


def bld_resp(api, resp):
    resp = dict(
        name=api.get('name'),
        descr=api.get('descr'),
        dtype=api.get('dtype'),
        dsub=api.get('stype'),
        data=resp.json()
    )
    return resp, OK
