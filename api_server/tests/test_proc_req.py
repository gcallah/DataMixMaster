# Copyright © 2020 API MixMaster LLC. All rights reserved.

import os
import subprocess

import pytest
import yaml

from aql.parse import (
    BEFORE_QUERIES, FREQ, QUERIES, ID, POST_JOIN, FILTER,
    ORIGIN, SORT
)
from exceptions.exceptions import FileNotFoundErrorWithMsg
import datasource.stype as styp
import dataset.data_set as ds
import common.params as prms
import common.utils as utl
from api_server.proc_req import _get_query_str, STRIP_NAN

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
    spec_file_nm = "hi i don't exist"
    with pytest.raises(FileNotFoundErrorWithMsg):
        _get_query_str(
            spec_file_nm=spec_file_nm
        )


def test_query_str():
    """
    Test how we build an aql query.
    """
    query_str = _get_query_str(
        api_ids=['1', '2'],
        freq=styp.DAILY,
        origin='Monday'
    )
    assert yaml.safe_load(query_str) == {
        BEFORE_QUERIES: {
            FREQ: styp.DAILY,
            ORIGIN: 'Monday'
        },
        QUERIES: [{ID: '1'}, {ID: '2'}]
    }


def test_query_str_from_client_req():
    """
    Test how we build an aql query given only api_ids and frequency and that
    the request originates from a client.
    """
    query_str = _get_query_str(
        api_ids=['1', '2'],
        client_req=True,
        freq=styp.DAILY,
        sort=ds.ASC
    )
    assert yaml.safe_load(query_str) == {
        BEFORE_QUERIES: {
            FREQ: styp.DAILY
        },
        QUERIES: [{ID: '1'}, {ID: '2'}],
        POST_JOIN: {FILTER: STRIP_NAN,
                    SORT: ds.ASC}
    }
