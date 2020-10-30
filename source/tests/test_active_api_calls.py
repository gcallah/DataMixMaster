# Copyright © 2020 API MixMaster LLC. All rights reserved.

from http.client import OK

from source.api import load_db


def test_active_api_calls(client):
    """
    Calls /API/<api_id> for all active apis in our database.
    """
    apis_db = load_db()
    active_api_ids = [i for i, api in apis_db.items() if api['active']]

    for api_id in active_api_ids:
        resp = client.get(f'/API/{api_id}')
        assert resp.status_code == OK
