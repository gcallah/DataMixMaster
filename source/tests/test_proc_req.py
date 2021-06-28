# Copyright © 2020 API MixMaster LLC. All rights reserved.

import os
import subprocess

import pytest
import yaml

from aql.parse import BEFORE_QUERIES, FREQ, QUERIES, ID
from exceptions.exceptions import FileNotFoundErrorWithMsg
import common.utils as utl
from source.constants import API_IDS
from source.proc_req import _get_query_str

PROC_REQ = f"{utl.get_home_dir()}/{utl.get_proc_req_dir()}/proc_req.py"


def test_proc_req():
    """
    Run our process request process and make sure it exits with 0.
    """
    env = os.environ.copy()
    env[API_IDS] = '1'
    result = subprocess.run(PROC_REQ,
                            stdout=subprocess.PIPE,
                            env=env,
                            text=True)
    assert result


def test_open_non_existant_spec_file():
    """
    Test that we correctly handle a FileNotFoundError when opening a Spec file.
    """
    spec_file_nm = "hi i don't exist"
    with pytest.raises(FileNotFoundErrorWithMsg):
        _get_query_str(
            spec_file_nm=spec_file_nm
        )


def test_get_query_str_from_api_ids():
    """
    Test that we correctly handle a FileNotFoundError when opening a Spec file.
    """
    query_str = _get_query_str(
        api_ids=['1', '2'],
        freq='1D',
    )
    assert yaml.load(query_str) == {
        BEFORE_QUERIES: {
            FREQ: '1D'
        },
        QUERIES: [{ID: '1'}, {ID: '2'}]
    }
