import json
import os

api_data = os.getenv("API_DATA")


def load_all_api_configs():
    file = open(api_data, "r")
    return json.loads(file.read())["apis_database"]


def get_api_config(api_id: int) -> dict():
    apis_db = load_all_api_configs()
    matching_apis = [api for api in apis_db if api['model ID'] == api_id]

    # there should be one and only one api with a given id
    if len(matching_apis) >= 2:
        raise Exception(f"More than one api found with model ID = {api_id}")

    if len(matching_apis) == 0:
        raise Exception(f"No api found with model ID = {api_id}")

    return matching_apis[0]
