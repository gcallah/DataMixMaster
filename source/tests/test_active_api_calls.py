# Copyright © 2020 API MixMaster LLC. All rights reserved.

import random
import warnings
from http.client import OK

from source.api import load_db


def test_active_api_calls(client):
    """
    Calls /API/<api_id> for active apis in our database.

    When run locally, this will test only 10 randomly-chosen active apis.

    TODO: When run in our CI test-runner, test all API calls.
    """
    apis_db = load_db()
    active_api_ids = [i for i, api in apis_db.items() if api['active']]
    active_api_ids = random.choices(active_api_ids, k=10)

    for api_id in active_api_ids:
        resp = client.get(f'/fetch_data?api_ids={api_id}')
        if resp.status_code != OK:
            warnings.warn(f"API (id = {api_id}) call failed.")
