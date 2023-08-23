import aql.parse_tree as ptr

import data.freq as frq

import report.data_set as ds

DEF_NOT_IMPL_MSG = "We've encountered a problem."

FAILED_API_CALL_EX_CODE = 500

FREQ = ptr.FREQ  # for tests


def run_aql_prog(dsrc_ids: list,
                 title: str,
                 missing_data: str,
                 freq: str) -> ds.DataSet:
    prog = ptr.create_tree()
    prog = add_params(prog,
                      dsrc_ids,
                      title,
                      missing_data,
                      freq)
    print("About to exec AQL program.")
    return prog.exec()


def add_params(prog,
               dsrc_ids: list,
               title: str,
               missing_data: str,
               freq: str):
    for src_id in dsrc_ids:
        ptr.add_comp(prog, ptr.ID, src_id)
    ptr.add_comp(prog, ptr.TITLE, title)
    ptr.add_comp(prog, ptr.MISSING_DATA, missing_data)
    ptr.add_comp(prog, ptr.FREQ, freq)
    ptr.add_comp(prog, ptr.SORT, ptr.DEF_SORT)
    return prog


"""
Test data.
"""

TEST_TREE = ptr.create_tree()
TEST_FREQ = frq.get_default()
