import json
import os
# import importlib
import requests


api_data = os.getenv("API_DATA")


def call_endpoint(api_id):
    api = get_api(api_id)

    method = api.get('method', 'GET')
    url = burl(api)
    headers = api.get('headers')
    data = json.dumps(api.get('payload'))

    req = requests.request(method, url, headers=headers, data=data)

    return req.json()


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
    url = f"{api['url']}"
    if 'api_key' in api:
        url += f"&api_key={api['api_key']}"
    if 'file_type' in api:
        url += f"&file_type={api['file_type']}"
    return url
