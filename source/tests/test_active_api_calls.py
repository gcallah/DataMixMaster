# Copyright © 2020 API MixMaster LLC. All rights reserved.
import os
import random
import warnings
from http.client import OK

from source.api_db import get_active_APIs

NUM_TEST_CALLS = "NUM_TEST_CALLS"
DEF_TEST_CALLS = "4"


def test_active_api_calls(client):
    """
    Calls /API/<api_id> for active apis in our database.
    When run locally, this will test only DEF_TEST_CALLS
    randomly-chosen active apis.

    TODO: When run in our CI test-runner, test all API calls.
    """
    active_api_ids = get_active_APIs()

    test_api_ids = random.sample(
        list(active_api_ids.keys()),
        k=int(os.getenv(NUM_TEST_CALLS, DEF_TEST_CALLS))
    )

    for api_id in test_api_ids:
        if client.get(f'/fetch_data?api_ids={api_id}').status_code != OK:
            warnings.warn(f"API (id = {api_id}) call failed.")
    return True
