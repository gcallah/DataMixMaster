import json
import os
import requests


api_data = os.getenv("API_DATA")


def call(api_id):
    api = get_api(api_id)

    method = api.get('method', 'GET')
    url = burl(api)
    headers = api.get('headers')
    data = json.dumps(api.get('payload'))

    resp = requests.request(method, url, headers=headers, data=data)

    return bresp(api, resp)


def get_api(api_id: int) -> dict():
    # we could keep apis_db open I believe...
    apis_db = load_db()
    if str(api_id) in apis_db:
        return apis_db[str(api_id)]
    else:
        raise Exception(f"No api found with ID = {api_id}")


def load_db():
    file = open(api_data, "r")
    return json.loads(file.read())


def burl(api):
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


def bresp(api, resp):
    return dict(
        name=api.get('name'),
        descr=api.get('descr'),
        dtype=api.get('dtype'),
        dsub=api.get('stype'),
        data=resp.json()
    )
