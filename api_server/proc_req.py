#!/usr/bin/env python3

# Copyright 2020-2021 API MixMaster LLC. All rights reserved.
import json
import os
from http.client import OK
from pathlib import Path

import werkzeug as wz

import common.log as lg
import common.params as cp

from aql.parse import parse_aql
import aql as aql
import aql.parse_tree as ptr
from exceptions.exceptions import ExceptionWithCodeAndMsg
import report.data_set as ds
import report.rpt_params as rparam

# subprocess response from the rest of stdout
RESP_SEP = '|?|'
# separates parts of subprocess response
FLD_SEP = '|||'

CLIENT_REQ = 'client_req'

STRIP_NAN = rparam.STRIP_NAN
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
    params = get_params(param_src)
    aql_str = params.get(SPEC_STR)
    if not aql_str:
        aql_str = read_aql_file(params.get(SPEC_FILE_NM))
    print(f'{aql_str=}')
    if aql_str:
        prog = parse_aql(aql_str, **params)
    else:
        prog = ptr.create_tree()
        prog = add_params(prog, params)
    print("About to exec AQL program.")
    return prog.exec()


def add_params(prog, params):
    src_ids = params.get(cp.API_IDS)
    if src_ids:
        for src_id in src_ids.split(','):
            ptr.add_comp(prog, ptr.ID, src_id)
    freq = params.get(ptr.FREQ)
    if freq:
        ptr.add_comp(prog, ptr.FREQ, freq)
    ptr.add_comp(prog, ptr.MISSING_DATA, params.get(ptr.MISSING_DATA,
                                                    ptr.DEF_MD))
    ptr.add_comp(prog, ptr.TITLE, params.get(ptr.TITLE, ''))
    ptr.add_comp(prog, ptr.SORT, params.get(ptr.SORT, ptr.DEF_SORT))
    return prog


def read_aql_file(file_nm):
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


def get_params(params: dict):
    props = cp.create_props('props',
                            contents=cp.dict2params(params))
    return cp.to_dict(props)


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
