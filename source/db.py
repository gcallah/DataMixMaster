import json
import os


api_data = os.getenv("API_DATA")


def load_api_db():
    file = open(api_data, "r")
    return json.loads(file.read())


def get_api_data(api_id: int) -> dict():
    # we could keep apis_db open I believe...
    apis_db = load_api_db()
    if str(api_id) in apis_db:
        return apis_db[str(api_id)]
    else:
        raise Exception(f"No api found with ID = {api_id}")
