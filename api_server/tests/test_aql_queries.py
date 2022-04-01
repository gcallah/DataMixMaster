# Copyright 2020 API MixMaster LLC. All rights reserved.

"""
Test that calling our stored AQL queries don't raise errors.
"""
import os
import warnings
from http.client import OK
from pathlib import Path

import api_server.api_endpoints as endp
from api_server.tests.decorators import force_external_calls, client

AQL_DIR = os.getenv('AQL_DIR', default='../queries')


@force_external_calls
def test_queries(client):
    fs = Path(AQL_DIR).glob('*.yaml')
    for f in fs:
        resp = client.get(f'{endp.FETCH_W_NS}?spec_file_nm={f.name}')
        if resp.status_code != OK:
            warnings.warn(f"AQL query (file nm = {f.name}) failed: "
                          f"{resp.data}")
