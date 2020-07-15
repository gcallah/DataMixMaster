import json
import os

api_data = os.getenv("API_DATA")


def load_all():
    file = open(api_data, "r")
    return json.loads(file.read())["apis_database"]


def select_one(resource) -> dict():
    apis_db = load_all()
    matching_apis = [api for api in apis_db if _name_matches(resource, api)]
    return matching_apis[0]


def _name_matches(resource, api: dict()):
    return api['name'] == type(resource).__name__
