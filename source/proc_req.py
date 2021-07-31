#!/usr/bin/env python3

# Copyright 2020-2021 API MixMaster LLC. All rights reserved.
import json
import yaml
import os
import werkzeug.exceptions as wz
from http.client import OK
from pathlib import Path
from typing import Optional, List

from propargs.propargs import PropArgs, get_prop

import common.str_utils as sutl
import common.log as lg
from aql.parse import (
    parse_aql, QUERIES, BEFORE_QUERIES, FREQ, ID, POST_JOIN,
    FILTER
)
import aql.implemented as impl
from source.constants import (
    SUB_PROC_RESP_SEP, API_IDS, API_ID,
    STRIP_NAN  # noqa
)
from exceptions.exceptions import (
    ExceptionWithCodeAndMsg,
    FileNotFoundErrorWithMsg  # noqa
)
from source.data_set import DataSet
from source.req_handler import CLIENT_REQ

AQL_DIR = os.getenv("AQL_DIR", default="../queries")
DEF_NOT_IMPL_MSG = "This join is not yet implemented."
SPEC_STR = 'SPEC_STR'


def main():
    try:
        lg.log_debug("In sub-process; fetching data set.")
        ds = _fetch_ds()
    except ExceptionWithCodeAndMsg as ex:
        http_code = ex.http_code
        payload = ex.message
    except wz.HTTPException as ex:
        http_code = ex.code
        payload = ex.description
    else:
        http_code = OK
        payload = json.dumps(ds.to_json())
    print_response(http_code, payload)


def print_response(http_code, payload):
    print(f'{http_code}{SUB_PROC_RESP_SEP}{payload}')


def _fetch_ds() -> DataSet:
    pa = PropArgs.create_props('props', prop_dict=_env_to_prop_dict())
    api_ids = get_prop(API_IDS)
    query_str = _get_query_str(
        api_id=get_prop(API_ID),
        api_ids=api_ids.split(',') if api_ids else None,
        spec_file_nm=get_prop('SPEC_FILE_NM'),
        spec_str=get_prop(SPEC_STR),
        client_req=sutl.is_true(get_prop(CLIENT_REQ)),
        freq=get_prop(FREQ)
    )
    lg.log_debug(f"In sub-process; {query_str=}")
    prog = parse_aql(query_str, **_pa_to_kwargs(pa))
    if impl.implemented(prog):
        lg.log_debug(f"In sub-process; prog={str(prog)}")
        return prog.exec()
    else:
        # todo: write test where this is raised
        raise wz.NotImplemented(DEF_NOT_IMPL_MSG)


def _get_query_str(
        api_id: str = None,
        api_ids: List[str] = None,
        spec_file_nm: Optional[str] = None,
        spec_str: Optional[str] = None,
        client_req: Optional[bool] = False,
        freq: Optional[str] = None,
) -> str:
    if spec_str:
        return spec_str
    elif spec_file_nm:
        return _get_from_file(spec_file_nm)
    elif api_ids:
        return _make_query_str(api_ids, client_req, freq)
    elif api_id:
        return _make_query_str([api_id], client_req, freq)


def _get_from_file(file_nm):
    file_dir = Path(AQL_DIR)
    file = file_dir / file_nm
    try:
        query_str = file.read_text()
    except FileNotFoundError:
        raise FileNotFoundErrorWithMsg(
            f"Could not find an AQL file with the following name: {file_nm}"
        )
    return query_str


def _make_query_str(
        api_ids: list,
        client_req: Optional[bool] = None,
        freq: Optional[str] = None
):
    aql_dct = {}
    if freq:
        aql_dct[BEFORE_QUERIES] = {FREQ: freq}
    aql_dct[QUERIES] = [{ID: id_} for id_ in api_ids]
    if client_req:
        aql_dct[POST_JOIN] = {FILTER: STRIP_NAN}
    return yaml.dump(aql_dct)


def _env_to_prop_dict():
    """
    Assemble all environment variables into a dict that can initialize PropArgs
    """
    env = os.environ
    return {k: dict(val=val) for k, val in env.items()}


def _pa_to_kwargs(pa: PropArgs):
    """
    Return PropArgs as dict.
    """
    return {k: pa.get(k) for k in pa}


if __name__ == "__main__":
    main()
