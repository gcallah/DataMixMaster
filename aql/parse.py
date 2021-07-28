#!/usr/bin/env python3

# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Module for parsing an AQL string into an AQL Program.
"""
import re
import sys
from typing import Union, List

import yaml

import source.data_set as ds

from common.log import log_info
from aql.obj import (
    AQLProg, AQLObject, AQLDict, AQLList, AQLRowJoin, AQLRowJoins, AQLJoin,
    ResampleColTI, NameColTI, TypeColTI, FormatColTI, AQLTitle, AQLStart,
    AQLFilter, AQLPostJoin, RenameColTI, AQLColSpec, AQLColSpecs, AQLRowCond,
    AQLRowSpec, AQLIndexShift, AQLIndexSpec, AQLSourceID, AQLQuery, AQLField,
    AQLQueries, AQLOrient, AQLReduce, AQLSort
)
from exceptions.exceptions import BadQueryError


def parse_filter(instr: str) -> AQLFilter:
    """
    The filter instr is a string.
    """
    return AQLFilter(FILTER, instr)


def parse_start(instr: str) -> AQLStart:
    """
    The start instr is a string.
    """
    return AQLStart(START, instr)


def parse_title(instr: str) -> AQLTitle:
    """
    The title instr is a string.
    """
    # print(f"In parse_title - instr is {instr}")
    return AQLTitle(TITLE, instr)


def parse_orient(instr: str) -> AQLOrient:
    """
    The orient instr is a string.
    """
    return AQLOrient(ORIENT, instr)


VALID_SORTS = [ds.ASC, ds.DESC]


def parse_sort(instr: str) -> AQLSort:
    """
    `instr` must be in VALID_SORTS
    """
    lower_instr = instr.lower()
    assert lower_instr in VALID_SORTS
    return AQLSort(SORT, lower_instr)


ROW_JOIN = 'row_join'
START = 'start'
TITLE = 'title'
FILTER = 'filter'
ORIENT = 'orient'
SORT = 'sort'
POST_JOIN_INSTR = {
    TITLE: parse_title,
    START: parse_start,
    FILTER: parse_filter,
    ORIENT: parse_orient,
    SORT: parse_sort
}


def parse_post_join_instr(nm, instr):
    if nm not in POST_JOIN_INSTR:
        raise BadQueryError(f"Unknown post-join instr: {nm}")
    # print(f"Recognized section {nm}")
    return POST_JOIN_INSTR[nm](instr)


def parse_post_join(section: dict) -> AQLDict:
    """
    A post-join section is a dict of post-join instructions.
    """
    # print(f"In parse_post_join - section is {section}")
    if not section:
        raise BadQueryError("Post-join contains no post-join instr.")
    dct = dict()
    for nm, instr in section.items():
        dct[nm] = parse_post_join_instr(nm, instr)
    return AQLPostJoin(
        POST_JOIN,
        dct=dct
    )


def parse_reduce_ids(nm: str, instr: List[str]):
    """
    Reduce ids are a list of strings.
    """
    return AQLList(nm, [AQLObject(str(o)) for o in instr])


def parse_reduce_func(nm: str, instr: str):
    """
    A reduce instruction is a string.
    """
    return AQLField(nm, instr)


IDS = 'ids'
REDUCE_FUNC = 'func'
REDUCE_INSTRS = {
    IDS: parse_reduce_ids,
    REDUCE_FUNC: parse_reduce_func
}


def parse_reduce_instr(nm, instr):
    if nm not in REDUCE_INSTRS:
        raise BadQueryError(f"Unknown reduce instr: {nm}")
    # print(f"Recognized section {nm}")
    return REDUCE_INSTRS[nm](nm, instr)


def parse_reduce(section: dict) -> AQLReduce:
    if not section:
        raise BadQueryError("Reduce section contains no reduce instr.")
    dct = dict()
    for nm, instr in section.items():
        dct[nm] = parse_reduce_instr(nm, instr)
    return AQLReduce(
        REDUCE,
        dct=dct
    )


def parse_row_join(lst):
    """
    A row join section is a list of QUERY_IDs.
    """
    # print("In parse_row_join")
    return AQLRowJoin(ROW_JOIN, [AQLObject(str(o)) for o in lst])


def parse_row_joins(spec: list) -> AQLList:
    """
    A row joins section is a list of "row join"s.
    """
    # print("In parse_row_joins")
    lst = []
    for elm in spec:
        lst.append(parse_row_join(elm))
    return AQLRowJoins(ROW_JOINS, lst)


ROW_JOINS = 'row-joins'
DEF_JOIN_ORD = [ROW_JOINS]
JOIN_SPECS = {
    ROW_JOINS: parse_row_joins
}


def parse_join_spec(nm: str, spec):
    """
    A join spec is
        JOIN_SPEC_NM: JOIN_SPEC
    """
    if nm not in JOIN_SPECS:
        raise BadQueryError(f"Unknown join spec name: {nm}")
    return JOIN_SPECS[nm](spec)


def parse_join(section: dict):
    """
    A join query is
        "join"
    followed by one or more
        JOIN_SPEC_NM: JOIN_SPEC
    """
    # print("In parse_join")
    if not section:
        raise BadQueryError("join contains no join spec.")
    dct = dict()
    for nm, spec in section.items():
        dct[nm] = parse_join_spec(nm, spec)
    return AQLJoin(
        JOIN,
        dct=dct,
        order=DEF_JOIN_ORD
    )


def parse_rename(ti: str) -> RenameColTI:
    """
    A rename TI is a string.
    """
    return RenameColTI(RENAME, ti)


def parse_format(ti: str) -> FormatColTI:
    """
    A format TI is a string.
    """
    return FormatColTI(FORMAT, ti)


def parse_label(ti: str) -> AQLObject:
    """
    A label resample param is a string.
    """
    return AQLField(LABEL, ti)


def parse_closed(ti: str) -> AQLObject:
    """
    A closed resample param is a string.
    """
    return AQLField(CLOSED, ti)


def parse_func(ti: str) -> AQLObject:
    """
    A func resample param is a string.
    """
    return AQLField(FUNC, ti)


FUNC = 'func'
CLOSED = 'closed'
LABEL = 'label'
RESAMPLE_PARAM = {
    FUNC: parse_func,
    CLOSED: parse_closed,
    LABEL: parse_label,
}


def parse_resample_ti(nm, param):
    """
    RESAMPLE PARAM NAME and RESAMPLE PARAM
    """
    if nm not in RESAMPLE_PARAM:
        raise BadQueryError(f"Unknown resample TI {nm}")
    return RESAMPLE_PARAM[nm](param)


def parse_resample(ti: dict):
    """
    A resample spec is one or more of
        RESAMPLE_PARAM_NAME: RESAMPLE PARAM
    """
    # print(f"In parse_query_sec")
    if not ti:
        raise BadQueryError("Resample has no instructions.")
    dct = dict()
    for nm, param in ti.items():
        dct[nm] = parse_resample_ti(nm, param)
    return ResampleColTI(RESAMPLE, dct)


def parse_type(ti: str) -> TypeColTI:
    """
    A type TI is a string.
    """
    return TypeColTI(TYPE, ti)


def parse_name(ti: str) -> NameColTI:
    """
    A name TI is a string.
    """
    return NameColTI(NAME, ti)


def get_dict_mbrs(section: str, cmnds: dict, valid_cmnds: dict) -> AQLDict:
    dct = dict()
    for key in cmnds:
        if key not in valid_cmnds:
            raise BadQueryError(f"Invalid command in {section}: {key}")
        dct[key] = valid_cmnds[key](cmnds[key])
    return dct


COL_TI = 'col trans inst'
NAME = 'name'
TYPE = 'type'
RENAME = 'rename'
FORMAT = 'format'
RESAMPLE = 'resample'
DEF_COL_TIS_ORDER = [NAME, TYPE, RESAMPLE, FORMAT, RENAME]
COL_TIS = {
    NAME: parse_name,
    TYPE: parse_type,
    RESAMPLE: parse_resample,
    FORMAT: parse_format,
    RENAME: parse_rename
}


def parse_col_TIs(ti: dict) -> AQLDict:
    """
    Col Transformation Instructions are a dictionary of col instructions. So:
        COL_TIS_NAME: COL_TIS_BODY
    """
    # print("In parse_col_TIs")
    dct = get_dict_mbrs("Column transforms", ti, COL_TIS)
    return AQLColSpec(COL_TI, dct, DEF_COL_TIS_ORDER)


def parse_col_spec(col_spec: dict) -> AQLColSpecs:
    """
    The column spec is a list of column transformation instructions.
    """
    # print("In parse_cols")
    lst = []
    for elm in col_spec:
        lst.append(parse_col_TIs(elm))
    return AQLColSpecs(COLS, lst)


def parse_row_cond(ti: str) -> AQLRowCond:
    """
    A row condition is a string.
    """
    # print("In cond")
    return AQLRowCond(ROW_COND, ti)


def parse_row_spec(row_spec: list) -> AQLRowSpec:
    """
    The row spec is a list of row conditions.
    """
    # print("In parse_rows")
    lst = []
    for elm in row_spec:
        lst.append(parse_row_cond(elm))
    return AQLRowSpec(ROWS, lst)


def parse_index_shift(ti: str) -> AQLIndexShift:
    """
    An index shift is a string.
    """
    # print(f"In parse_shift {ti}")
    return AQLIndexShift(SHIFT, ti)


SHIFT = 'shift'
INDEX_TIS = {
    SHIFT: parse_index_shift
}


def parse_index(index_spec: dict) -> AQLDict:
    """
    The index spec is a dictionary of index transformation instructions.
    So one or more of
        INDEX_TRANS_NAME: INDEX_TRANS_BODY
    """
    # print(f"In parse_index {index_spec}")
    dct = get_dict_mbrs("Index section", index_spec, INDEX_TIS)
    return AQLIndexSpec(INDEX, dct)


def parse_source_id(id_spec: str) -> AQLSourceID:
    """
    The api id is a string
    """
    return AQLSourceID(ID, id_spec)


QUERY = 'query'
COLS = 'cols'
ROWS = 'rows'
INDEX = 'index'
ID = 'id'
ROW_COND = 'row_cond'
DEF_QUERY_SPEC_ORD = [ID, INDEX, ROWS, COLS]
QUERY_SPECS = {
    ID: parse_source_id,
    INDEX: parse_index,
    ROWS: parse_row_spec,
    COLS: parse_col_spec,
}


def parse_query_spec(spec_nm: str, spec: dict) -> AQLObject:
    """
    An Query Specification is dictionary with one or more of
        SPEC_NAME: SPEC_BODY
    """
    # print(f"In parse_query_spec")
    if spec_nm not in QUERY_SPECS:
        raise BadQueryError(f"Unknown query spec name: {spec_nm}")
    # print(f"Recognized query spec {spec_nm}")
    return QUERY_SPECS[spec_nm](spec)


def parse_query_sec(query_specs: dict) -> AQLQuery:
    """
    An Query Section is comprised of one or more Query Specifications
    """
    # print(f"In parse_query_sec")
    if not query_specs:
        raise BadQueryError("Query contains no query specs.")
    dct = dict()
    for spec_nm, spec in query_specs.items():
        dct[spec_nm] = parse_query_spec(spec_nm, spec)
    return AQLQuery(QUERY, dct, order=DEF_QUERY_SPEC_ORD)


def parse_queries(section: list) -> AQLList:
    """
    The Queries Section is a list of of zero or more Query Sections.
    """
    # print(f"In parse_queries {section}")
    if not section:
        return AQLQueries(QUERIES, [AQLObject(None)])
    query_secs = []
    for spec in section:
        query_secs.append(parse_query_sec(spec))
    return AQLQueries(
        name=QUERIES,
        lst=query_secs
    )


def parse_origin(feature: str) -> AQLObject:
    """
    The origin is a string.
    """
    return AQLObject(feature)


def parse_freq(feature: str) -> AQLObject:
    """
    The frequency is a string.
    """
    return AQLObject(feature)


FREQ = 'freq'
ORIGIN = 'origin'
FEATURES = {
    FREQ: parse_freq,
    ORIGIN: parse_origin
}


def parse_feature(name: str, feature: Union[str, dict]) -> AQLObject:
    """
    A feature is a string name and its associated value.
    """
    # print("In parse_feature")
    if name not in FEATURES:
        raise BadQueryError(f"Unknown feature name: {name}")
    return FEATURES[name](feature)


def parse_before_queries(section: dict) -> AQLDict:
    """
    The before-queries section consists of either
        (1) None
        or
        (2) One or more of:
            FeatureName: FeatureBody
    """
    # print("In parse_before_queries")
    if not section:
        return AQLDict(BEFORE_QUERIES, {BEFORE_QUERIES: None})
    dct = dict()
    for nm, feature in section.items():
        dct[nm] = parse_feature(nm, feature)
    return AQLDict(BEFORE_QUERIES, dct)


def parse_consts(section: None) -> AQLDict:
    """
    The consts section merely defines the NO_CHANGE const. So the section
    is merely a null value.
    """
    return AQLDict(CONSTS, {CONSTS: AQLObject(section)})


def parse_section(name: str, section: dict) -> AQLObject:
    """
    An AQL section consists of one or more of:
        SectionName: SectionBody
    """
    # print(f"Recognized section {name}")
    return SECTIONS[name](section)


def _load_env_vars(yaml_str: str, **kwargs):
    """
    Load env vars into yaml string.

    Expressions of the form ${ENV_VAR} are replaced by the environment variable
    ENV_VAR or None if ENV_VAR is not set.

    Expressions of the form ${ENV_VAR:<default>} are replaced by the
    environment variable ENV_VAR or <default> if ENV_VAR is not set.
    """
    pattern = re.compile(r'.*?\${(\w+)}.*?')
    matches = pattern.findall(yaml_str)
    for m in matches:
        yaml_str = yaml_str.replace(
            f'${{{m}}}', kwargs.get(m, 'null')
        )
    pattern = re.compile(r'''.*?\${(\w+):(['"]?(\w|\s)+['"]?)}.*?''')
    matches = pattern.findall(yaml_str)
    for m in matches:
        key = m[0]
        default = m[1]
        yaml_str = yaml_str.replace(
            f'${{{key}:{default}}}', kwargs.get(key, default)
        )
    return yaml_str


def load_yaml(yaml_str: str, **kwargs):
    """
    Safely load a yaml program from str param.
    """
    yaml_str = _load_env_vars(yaml_str, **kwargs)

    # per pyyaml's warning, we load using safe_load:
    # https://github.com/yaml/pyyaml/wiki/PyYAML-yaml.load(input)-Deprecation
    return yaml.safe_load(yaml_str)


AQL_PROG = 'AQL program'
CONSTS = 'consts'
BEFORE_QUERIES = 'before-queries'
QUERIES = 'queries'
JOIN = 'join'
REDUCE = 'reduce'
POST_JOIN = 'post-join'
DEF_PROG_EXEC_ORD = [BEFORE_QUERIES, QUERIES, REDUCE, JOIN, POST_JOIN]
SECTIONS = {
    CONSTS: parse_consts,
    BEFORE_QUERIES: parse_before_queries,
    QUERIES: parse_queries,
    JOIN: parse_join,
    REDUCE: parse_reduce,
    POST_JOIN: parse_post_join
}


def parse_aql(yaml_text: str, **kwargs) -> AQLProg:
    """
    An AQL program consists of zero or more instances of:
        Section
    """
    yaml_prog = load_yaml(yaml_text, **kwargs)
    dct = get_dict_mbrs("Section parsing", yaml_prog, SECTIONS)
    return AQLProg(
        name=AQL_PROG,
        dct=dct,
        order=DEF_PROG_EXEC_ORD
    )


def main():
    if len(sys.argv) < 2:
        log_info(f"Usage: {sys.argv[0]} [yaml_file]")
        return
    yaml_file = open(sys.argv[1], "r")
    yaml_text = yaml_file.read()
    aql = parse_aql(yaml_text)
    aql.pretty_print()


if __name__ == '__main__':
    main()
