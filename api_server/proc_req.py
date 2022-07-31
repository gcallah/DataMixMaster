#!/usr/bin/env python3

# Copyright 2020-2021 API MixMaster LLC. All rights reserved.
import json
import yaml
import os
import werkzeug.exceptions as wz
from http.client import OK
from pathlib import Path
from typing import Optional

import common.str_utils as sutl
import common.log as lg
import common.params as cp

from aql.aql_entities import QUERIES
import aql.aql_prog as aqlp
import aql.aql_query as aqry
from aql.parse import (
    parse_aql, SORT, FREQ, ORIGIN
)
import aql.implemented as impl
import aql as aql
from exceptions.exceptions import (
    ExceptionWithCodeAndMsg,
)
import report.data_set as ds
import report.rpt_params as rparams

# subprocess response from the rest of stdout
RESP_SEP = '|?|'
# separates parts of subprocess response
FLD_SEP = '|||'

CLIENT_REQ = 'client_req'

STRIP_NAN = 'strip_nan'
PROJ_DIR = os.getenv('PROJ_DIR')
AQL_DIR = os.getenv('AQL_DIR', default=f"{PROJ_DIR}/queries")
DEF_NOT_IMPL_MSG = "This join is not yet implemented."
SPEC_STR = 'SPEC_STR'
SPEC_FILE_NM = 'SPEC_FILE_NM'
NO_FILTER = 'no_filter'

FAILED_API_CALL_EX_CODE = 500


def print_response(http_code, payload):
    print(f'{RESP_SEP}{http_code}{FLD_SEP}{payload}{RESP_SEP}')


def fetch_ds(param_src) -> ds.DataSet:
    (query_str, params) = _get_query_str_and_params(param_src)
    prog = parse_aql(query_str, **params)
    if impl.implemented(prog):
        print("About to exec AQL program.")
        return prog.exec()
    else:
        # No, no raising wz errors except in endpoints file!
        raise wz.NotImplemented(DEF_NOT_IMPL_MSG)


def _get_query_str(params):
    ret = params.get(SPEC_STR, '')
    if not ret:
        ret = _get_from_file(params.get(SPEC_FILE_NM, ''))
        if not ret:
            client_req = sutl.is_true(cp.get_prop(CLIENT_REQ)),
            api_id = params.get(cp.API_ID)
            if api_id:
                api_list = [api_id]
            else:
                apis = params.get(cp.API_IDS, '')
                api_list = apis.split(',')
            # SPECIAL TEMPORARY KLUDGE TIME:
            if rparams.FILTER in params and params[rparams.FILTER]:
                params[rparams.MISSING_DATA] = params[rparams.FILTER]
                del params[rparams.FILTER]
            ret = _make_query_str(api_list,
                                  client_req,
                                  params.get(FREQ, ''),
                                  params.get(ORIGIN, ''),
                                  params.get(SORT, ''),
                                  params.get(rparams.MISSING_DATA, ''))
    return ret


def _get_from_file(file_nm):
    if not file_nm:
        return ''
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
        missing_data: Optional[str] = None
):
    aql_dct = {}
    if freq:
        aql_dct[aqlp.BEFORE_QUERIES] = {FREQ: freq}
    if origin:
        aql_dct[aqlp.BEFORE_QUERIES][ORIGIN] = origin
    aql_dct[QUERIES] = [{aqry.ID: id_} for id_ in api_ids]
    _add_post_join(aql_dct, client_req, sort, missing_data)
    return yaml.dump(aql_dct)


def _add_post_join(
        aql_dct,
        client_req: Optional[bool] = None,
        sort: Optional[str] = None,
        missing_data: Optional[str] = None
):
    aql_dct[aqlp.POST_JOIN] = {}
    if client_req:
        if missing_data and missing_data != NO_FILTER:
            aql_dct[aqlp.POST_JOIN][rparams.MISSING_DATA] = missing_data
        if sort:
            aql_dct[aqlp.POST_JOIN][SORT] = sort
    if not aql_dct[aqlp.POST_JOIN]:
        aql_dct.pop(aqlp.POST_JOIN)


def _get_query_str_and_params(params: dict):
    props = cp.create_props('props',
                            contents=cp.dict2params(params))
    query_str = _get_query_str(params)
    return (query_str, cp.to_dict(props))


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
