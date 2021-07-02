#!/usr/bin/env python3

# Copyright 2020-2021 API MixMaster LLC. All rights reserved.
import json
import os
from werkzeug.exceptions import HTTPException
from http.client import OK
from pathlib import Path
from typing import Optional, List

import yaml
from propargs.propargs import PropArgs

from aql.parse import (
    parse_aql, QUERIES, BEFORE_QUERIES, FREQ, ID, POST_JOIN,
    FILTER
)
import aql.implemented as impl
from source import str_utils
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


def main():
    try:
        ds = _fetch_ds()
    except ExceptionWithCodeAndMsg as ex:
        http_code = ex.http_code
        payload = ex.message
    except HTTPException as ex:
        http_code = ex.code
        payload = ex.description
    else:
        http_code = OK
        payload = json.dumps(ds.to_json())
    print(f'{http_code}{SUB_PROC_RESP_SEP}{payload}')


def _fetch_ds() -> DataSet:
    pa = PropArgs.create_props('props', prop_dict=_env_to_prop_dict())
    kwargs = _pa_to_kwargs(pa)
    api_ids = kwargs.get(API_IDS)
    query_str = _get_query_str(
        api_id=kwargs.get(API_ID),
        api_ids=api_ids.split(',') if api_ids else None,
        spec_file_nm=kwargs.get('SPEC_FILE_NM'),
        spec_str=kwargs.get('SPEC_STR'),
        client_req=str_utils.is_true(kwargs.get(CLIENT_REQ)),
        freq=kwargs.get(FREQ)
    )
    prog = parse_aql(query_str, **kwargs)
    if impl.implemented(prog):
        ds = prog.exec()
        return ds
    else:
        print("Not implemented!")
        # raise(NotImplemented)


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
