#!/usr/bin/env python3

# Copyright 2020-2021 API MixMaster LLC. All rights reserved.
import json
import yaml
import os
import werkzeug.exceptions as wz
from http.client import OK
from pathlib import Path
from typing import Optional, List

import common.str_utils as sutl
import common.log as lg
import common.params as prms

from aql.parse import (
    parse_aql, QUERIES, BEFORE_QUERIES, FREQ, ID, POST_JOIN,
    FILTER, ORIGIN, SORT
)
import aql.implemented as impl
import aql as aql
from exceptions.exceptions import (
    ExceptionWithCodeAndMsg,
)
import report.data_set as ds

# subprocess response from the rest of stdout
RESP_SEP = '|?|'
# separates parts of subprocess response
FLD_SEP = '|||'

CLIENT_REQ = 'client_req'

STRIP_NAN = 'strip_nan'
AQL_DIR = os.getenv("AQL_DIR", default="../queries")
DEF_NOT_IMPL_MSG = "This join is not yet implemented."
SPEC_STR = 'SPEC_STR'
NO_FILTER = 'no_filter'

FAILED_API_CALL_EX_CODE = 500


def print_response(http_code, payload):
    print(f'{RESP_SEP}{http_code}{FLD_SEP}{payload}{RESP_SEP}')


def fetch_ds(param_src) -> ds.DataSet:
    (query_str, params) = _get_query_str_and_params(param_src)
    print(f'{query_str=}; {params=}')
    prog = parse_aql(query_str, **params)
    if impl.implemented(prog):
        print("About to exec AQL program.")
        return prog.exec()
    else:
        # No, no raising wz errors except in endpoints file!
        raise wz.NotImplemented(DEF_NOT_IMPL_MSG)


def _get_query_str(  # noqa CFQ002
        api_id: str = None,
        api_ids: List[str] = None,
        spec_file_nm: Optional[str] = None,
        spec_str: Optional[str] = None,
        client_req: Optional[bool] = False,
        freq: Optional[str] = None,
        origin: Optional[str] = None,
        sort: Optional[str] = None,
        filtr: Optional[str] = None
) -> str:
    ret = ''
    if spec_str:
        ret = spec_str
    elif spec_file_nm:
        ret = _get_from_file(spec_file_nm)
    elif api_ids:
        ret = _make_query_str(api_ids, client_req, freq, origin, sort, filtr)
    elif api_id:
        ret = _make_query_str([api_id], client_req, freq, origin, sort, filtr)
    return ret


def _get_from_file(file_nm):
    file_dir = Path(AQL_DIR)
    file = file_dir / file_nm
    try:
        query_str = file.read_text()
    except FileNotFoundError:
        raise FileNotFoundError(
            f"Could not find an AQL file with the following name: {file_nm}"
        )
    return query_str


def _make_query_str(
        api_ids: list,
        client_req: Optional[bool] = None,
        freq: Optional[str] = None,
        origin: Optional[str] = None,
        sort: Optional[str] = None,
        filtr: Optional[str] = None
):
    aql_dct = {}
    if freq:
        aql_dct[BEFORE_QUERIES] = {FREQ: freq}
    if origin:
        aql_dct[BEFORE_QUERIES][ORIGIN] = origin
    aql_dct[QUERIES] = [{ID: id_} for id_ in api_ids]
    _add_post_join(aql_dct, client_req, sort, filtr)
    return yaml.dump(aql_dct)


def _add_post_join(
        aql_dct,
        client_req: Optional[bool] = None,
        sort: Optional[str] = None,
        filtr: Optional[str] = None
):
    aql_dct[POST_JOIN] = {}
    if client_req:
        if filtr != NO_FILTER:
            aql_dct[POST_JOIN][FILTER] = filtr or STRIP_NAN
        if sort:
            aql_dct[POST_JOIN][SORT] = sort
    if not aql_dct[POST_JOIN]:
        aql_dct.pop(POST_JOIN)


def _get_query_str_and_params(param_dict):
    props = prms.create_props('props',
                              contents=prms.dict2params(param_dict))
    api_ids = prms.get_prop(prms.API_IDS)
    query_str = _get_query_str(
        api_id=prms.get_prop(prms.API_ID),
        api_ids=api_ids.split(',') if api_ids else None,
        spec_file_nm=prms.get_prop('SPEC_FILE_NM'),
        spec_str=prms.get_prop(SPEC_STR),
        client_req=sutl.is_true(prms.get_prop(CLIENT_REQ)),
        freq=prms.get_prop(FREQ),
        origin=prms.get_prop(ORIGIN),
        sort=prms.get_prop(SORT),
        filtr=prms.get_prop(FILTER)
    )
    return (query_str, prms.to_dict(props))


def main():
    print('Running AQL interpreter.')
    try:
        lg.log_debug("In sub-process; fetching data set.")
        dset = fetch_ds(os.environ)
    except aql.FailedAPICallException as ex:
        http_code = FAILED_API_CALL_EX_CODE
        payload = ex.message
    except ExceptionWithCodeAndMsg as ex:
        http_code = ex.http_code
        payload = ex.message
    except wz.HTTPException as ex:
        http_code = ex.code
        payload = ex.description
    else:
        http_code = OK
        payload = json.dumps(dset.to_json(), sort_keys=False)
    print_response(http_code, payload)


if __name__ == "__main__":
    main()
