# Copyright © 2020 API MixMaster LLC. All rights reserved.
import os
import random
import warnings
import pytest
from http.client import OK

from data.json_db.api_db import get_apis
from api_server.tests.decorators import force_external_calls, client

NUM_API_TEST_CALLS = "NUM_TEST_CALLS"
DEF_NUM_API_TEST_CALLS = "4"


@pytest.mark.skip(
    "Skip until we create prod-like test DB and use it here."
)
@force_external_calls
def test_active_api_calls(client):
    """
    Calls /API/<api_id> for active apis in our database.
    When run locally, this will test only DEF_TEST_CALLS
    randomly-chosen active apis.
    """
    active_api_ids = get_apis(active_only=False)
    test_api_ids = random.sample(
        list(active_api_ids.keys()),
        k=int(os.getenv(NUM_API_TEST_CALLS, DEF_NUM_API_TEST_CALLS))
    )
    for api_id in test_api_ids:
        if client.get(f'/fetch_data?api_ids={api_id}').status_code != OK:
            warnings.warn(f"API (id = {api_id}) call failed.")
