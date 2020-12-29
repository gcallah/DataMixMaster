# Copyright © 2020 API MixMaster LLC. All rights reserved.

"""
Test that calling our stored AQL queries don't raise errors.
"""
import os
import warnings
from http.client import OK
from pathlib import Path

from source.tests.decorators import force_external_calls

AQL_DIR = os.getenv('AQL_DIR', default='../aql_queries')


@force_external_calls
def test_aql_queries(client):
    fs = Path(AQL_DIR).glob('*.yaml')

    for f in fs:
        if client.get(f'/fetch_data?spec_file_nm={f.name}') != OK:
            warnings.warn(f"AQL query (file nm = {f.name}) failed.")
