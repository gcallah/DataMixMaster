import json
import os

api_data = os.getenv("API_DATA")


def load_api_data():
    file = open(api_data, "r")
    return json.loads(file.read())["apis_database"]
