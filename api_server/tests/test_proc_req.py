# Copyright © 2020 API MixMaster LLC. All rights reserved.

import os
import subprocess

import pytest
import yaml

from aql.parse import (
    BEFORE_QUERIES, FREQ, QUERIES, ID, POST_JOIN, FILTER,
    ORIGIN, SORT
)
import datasource.stype as styp
import report.data_set as ds
import common.params as prms
import common.utils as utl
from api_server.proc_req import _get_query_str, STRIP_NAN, SPEC_FILE_NM

PROC_REQ = f"{utl.get_home_dir()}/{utl.get_proc_req_dir()}/proc_req.py"


def test_proc_req():
    """
    Run our process request process and make sure it exits with 0.
    """
    env = os.environ.copy()  # why are we copying this?
    env[prms.API_IDS] = '1'
    result = subprocess.run(PROC_REQ,
                            stdout=subprocess.PIPE,
                            env=env,
                            text=True)
    assert result


def test_open_non_existant_spec_file():
    """
    Test that we correctly handle a FileNotFoundError when opening a Spec file.
    """
    params = {SPEC_FILE_NM: "hi i don't exist"}
    with pytest.raises(FileNotFoundError):
        _get_query_str(params)
