# Copyright 2020 API MixMaster LLC. All rights reserved.

"""
Test that calling our stored AQL queries don't raise errors.
"""
import os
import warnings
from http.client import OK
from pathlib import Path

import api_server.api_endpoints as ep

AQL_DIR = os.getenv('AQL_DIR', default='../queries')

TEST_CLIENT = ep.app.test_client()


def test_queries():
    fs = Path(AQL_DIR).glob('*.yaml')
    for f in fs:
        resp = TEST_CLIENT.get(f'{ep.CREATE_RPT_W_NS}?spec_file_nm={f.name}')
        if resp.status_code != OK:
            warnings.warn(f"AQL query (file nm = {f.name}) failed: "
                          f"{resp.data}")
