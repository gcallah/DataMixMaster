# import importlib
# import requests

from source.db import get_api_data


def call_endpoint(api_id):
    api_data = get_api_data(api_id)
    print(api_data)
    # url = f"{api_data.url}&api_key={api_data.api_key}"
    # url += f"&file_type={api_data.file_type}"
    # req = requests.get(url)
    return {"Fake JSON": "Fake data"}
