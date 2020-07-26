import json
import os
import requests


api_data = os.getenv("API_DATA")


def call_endpoint(api_id):
    api = get_api(api_id)

    method = api.get('method', 'GET')
    url = burl(api)
    headers = api.get('headers')
    data = json.dumps(api.get('payload'))

    with requests.request(method, url, headers=headers, data=data) as req:
        req.encoding = 'utf-8'
        resp = ""
        for line in req.iter_lines(decode_unicode=True):
            resp += line

    return json.loads(resp)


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
    if 'apikey' in api:
        url += f"&apikey={api['apikey']}"
    if 'file_type' in api:
        url += f"&file_type={api['file_type']}"
    if 'access_key' in api:
        url += f"&access_key={api['access_key']}"
    if 'UserID' in api:
        url += f"&UserID={api['UserID']}"
    if 'api_token' in api:
        url += f"&api_token={api['api_token']}"
    #
    if '$$app_token' in api:
        url += f"$$app_token={api['$$app_token']}"

    return url
