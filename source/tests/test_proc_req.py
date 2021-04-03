# Copyright © 2020 API MixMaster LLC. All rights reserved.

import os
import subprocess

import pytest

from exceptions.exceptions import FileNotFoundErrorWithMsg
from source.constants import API_IDS
from source.proc_req import _get_query_str

PROC_REQ = './proc_req.py'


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
