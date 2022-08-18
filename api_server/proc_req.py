#!/usr/bin/env python3

# Copyright 2020-2021 API MixMaster LLC. All rights reserved.
import os
from pathlib import Path

import common.params as cp

from aql.parse import parse_aql
import aql.parse_tree as ptr
import report.data_set as ds

PROJ_DIR = os.getenv('PROJ_DIR')
AQL_DIR = os.getenv('AQL_DIR', default=f"{PROJ_DIR}/queries")
DEF_NOT_IMPL_MSG = "This join is not yet implemented."
SPEC_STR = 'SPEC_STR'
SPEC_FILE_NM = 'SPEC_FILE_NM'

FAILED_API_CALL_EX_CODE = 500

create_tree = ptr.create_tree
FREQ = ptr.FREQ


def fetch_ds(param_src) -> ds.DataSet:
    params = get_params(param_src)
    aql_str = params.get(SPEC_STR)
    if not aql_str:
        aql_str = read_aql_file(params.get(SPEC_FILE_NM))
    if aql_str:
        prog = parse_aql(aql_str, **params)
    else:
        prog = create_tree()
        prog = add_params(prog, params)
    print("About to exec AQL program.")
    return prog.exec()


def add_params(prog, params):
    src_ids = params.get(cp.API_IDS)
    if src_ids:
        for src_id in src_ids.split(','):
            ptr.add_comp(prog, ptr.ID, src_id)
    freq = params.get(FREQ)
    if freq:
        ptr.add_comp(prog, FREQ, freq)
    ptr.add_comp(prog, ptr.MISSING_DATA, params.get(ptr.MISSING_DATA,
                                                    ptr.DEF_MD))
    ptr.add_comp(prog, ptr.TITLE, params.get(ptr.TITLE, ''))
    ptr.add_comp(prog, ptr.SORT, params.get(ptr.SORT, ptr.DEF_SORT))
    return prog


def read_aql_file(file_nm, path=AQL_DIR):
    if not file_nm:
        return None
    file_dir = Path(path)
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
