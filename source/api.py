import json
import os
# import importlib
import requests


api_data = os.getenv("API_DATA")


def call_endpoint(api_id):
    api_data = get_api_data(api_id)
    print(api_data)
    url = f"{api_data['url']}&api_key={api_data['api_key']}"
    url += f"&file_type={api_data['file_type']}"
    req = requests.get(url)
    print(repr(req))
    return req.json()
    # return {"Fake JSON": "Fake data"}


def load_db():
    file = open(api_data, "r")
    return json.loads(file.read())


def get_api_data(api_id: int) -> dict():
    # we could keep apis_db open I believe...
    apis_db = load_db()
    if str(api_id) in apis_db:
        return apis_db[str(api_id)]
    else:
        raise Exception(f"No api found with ID = {api_id}")
