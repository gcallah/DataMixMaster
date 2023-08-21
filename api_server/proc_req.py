import os
from pathlib import Path

import aql.parse_tree as ptr
import report.data_set as ds
from report.rpt_form import (  # noqa F401
    API_IDS,
    FMT,
)

PROJ_DIR = os.getenv('PROJ_DIR')
AQL_DIR = os.getenv('AQL_DIR', default=f"{PROJ_DIR}/queries")
DEF_NOT_IMPL_MSG = "This join is not yet implemented."
SPEC_STR = 'SPEC_STR'
SPEC_FILE_NM = 'SPEC_FILE_NM'

FAILED_API_CALL_EX_CODE = 500

FREQ = ptr.FREQ


def fetch_ds(dsrc_ids: list,
             title: str,
             missing_data: str,
             params: dict) -> ds.DataSet:
    prog = ptr.create_tree()
    prog = add_params(prog,
                      dsrc_ids,
                      title,
                      missing_data,
                      params)
    print("About to exec AQL program.")
    return prog.exec()


def add_params(prog,
               dsrc_ids: list,
               title: str,
               missing_data: str,
               params: dict):
    for src_id in dsrc_ids:
        ptr.add_comp(prog, ptr.ID, src_id)
    freq = params.get(FREQ)
    if freq:
        ptr.add_comp(prog, FREQ, freq)
    ptr.add_comp(prog, ptr.MISSING_DATA, missing_data)
    ptr.add_comp(prog, ptr.TITLE, title)
    ptr.add_comp(prog, ptr.SORT, params.get(ptr.SORT, ptr.DEF_SORT))
    return prog


def read_aql_file(file_nm, path=AQL_DIR):
    file_dir = Path(path)
    f = file_dir / file_nm
    try:
        query_str = f.read_text()
    except FileNotFoundError:
        raise FileNotFoundError(
            f"Could not find an AQL file with the following name: {file_nm}"
        )
    return query_str


"""
Test data.
"""

TEST_TREE = ptr.create_tree()
