#!/usr/bin/env python3

# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Module for parsing an AQL string into an AQL Program.
"""
import re
import sys
from typing import Union

import yaml

import datasource.data_frame as dfr
import datasource.data_series as dsrs
import datasource.sort_order as sord
import report.rpt_params as rparam

from common.log import log_info

import aql.aql_entities as aent
# We are gradually eliminating this section. Instead use `aent.[VAR_NAME]`.
from aql.aql_entities import (
    AQLDict, AQLList, RowJoin, RowJoins, ProgJoin,
    ResampleColTI, NameTI, TypeColTI, FormatColTI,
    RenameColTI, ColSpec, ColSpecs, RowCond,
    RowSpec, IndexShift, IndexSpec, AQLQuery, AQLField,
    AQLQueries
)
# it is OK if we have say one name to use `from`... it is terrible when we
# are using 30!

ASC = sord.ASC
sample_valid_close = dfr.sample_valid_close
sample_func = dsrs.sample_func


"""
For this next set of parse functions (and many others below),
the object constructors check for good input, so we won't check here.
"""


def parse_filter(filt: str) -> aent.Filter:
    return aent.Filter(FILTER, filt)


def parse_start(date: str) -> aent.Start:
    return aent.Start(START, date)


def parse_title(title: str) -> aent.Title:
    return aent.Title(TITLE, title)


def parse_orient(orient: str) -> aent.Orient:
    return aent.Orient(ORIENT, orient)


ROW_JOIN = 'row_join'
START = 'start'
TITLE = 'title'
FILTER = rparam.FILTER
ORIENT = 'orient'
SORT = rparam.SORT


def parse_sort(order: str) -> aent.Sort:
    """
    `order` must be in sord.get_valid_orders()
    It appears we allow AQL to be case insensitive
    """
    right_case_order = order
    if sord.get_order_code_case() == sord.LOWER:
        right_case_order = order.lower()
    else:
        right_case_order = order.upper()
    if right_case_order not in sord.get_valid_orders():
        raise ValueError(f'Bad sort order in parse_sort: {order=}')
    return aent.Sort(SORT, right_case_order)


def parse_post_join_instr(instr, param):
    if instr not in POST_JOIN_INSTR:
        raise ValueError(f"Unknown post-join instr: {instr}")
    return POST_JOIN_INSTR[instr](param)


def parse_post_join(section: dict) -> AQLDict:
    """
    A post-join section is a dict of post-join instructions.
    """
    if not section:
        raise ValueError("Post-join contains no post-join instr.")
    pj_instrs = dict()
    for instr, param in section.items():
        pj_instrs[instr] = parse_post_join_instr(instr, param)
    return aent.PostJoin(aent.POST_JOIN, pj_instrs)


def parse_row_join(conds):
    """
    A row join section is a list of tags (tucked inside AQLObjects).
    These tags will be matched against tags in DataSets to do the row join.
    Right now there is no restriction on what strings may be tags.
    You could use the text of Hamlet as a tag if you'd like.
    """
    return RowJoin(ROW_JOIN, [aent.AQLObject(str(o)) for o in conds])


def parse_row_joins(spec: list) -> AQLList:
    """
    A row joins section is a list of "row join"s.
    """
    joins = []
    for join in spec:
        joins.append(parse_row_join(join))
    return RowJoins(ROW_JOINS, joins)


ROW_JOINS = aent.ROW_JOINS
JOIN_SPECS = {
    ROW_JOINS: parse_row_joins
}


def parse_join_spec(nm: str, spec):
    """
    A join spec is
        JOIN_SPEC_NM: JOIN_SPEC
    """
    if nm not in JOIN_SPECS:
        raise ValueError(f"Unknown join spec name: {nm}")
    return JOIN_SPECS[nm](spec)


def parse_join(section: dict):
    """
    A join query is
        "join"
    followed by one or more
        JOIN_SPEC_NM: JOIN_SPEC
    """
    if not section:
        raise ValueError("join contains no join spec.")
    sections = dict()
    for nm, spec in section.items():
        sections[nm] = parse_join_spec(nm, spec)
    return ProgJoin(aent.JOIN, sections)


def parse_rename(new_name: str) -> RenameColTI:
    """
    A rename transformation instruction can be any string.
    It will rename a column with that name.
    """
    return RenameColTI(RENAME, new_name)


def parse_format(fmt: str) -> FormatColTI:
    """
    Creates an AQL object to format a column.
    `fmt` must be a valid Python string formatter.
    These instructions are always applied to single-col
    DataSets, so no need to specify the column.
    """
    return FormatColTI(FORMAT, fmt)


def parse_label(label: str) -> aent.AQLObject:
    return AQLField(LABEL, label)


def parse_closed(closed: str) -> aent.AQLObject:
    if not dfr.is_valid_close(closed):
        raise ValueError(f'Bad value for parse_closed: {closed=}')
    return AQLField(CLOSED, closed)


def parse_func(func: str) -> aent.AQLObject:
    if not dsrs.is_valid_sampling_func(func):
        raise ValueError(f'Bad value for parse_func: {func=}')
    return AQLField(FUNC, func)


FUNC = aent.FUNC
CLOSED = aent.CLOSED
LABEL = aent.LABEL
RESAMPLE_PARAM = {
    FUNC: parse_func,
    CLOSED: parse_closed,
    LABEL: parse_label,
}
VALID_RESAMPLE_FUNC = FUNC  # for testing!


def is_valid_resample(nm):
    return nm in RESAMPLE_PARAM


def parse_resample_ti(nm, param):
    """
    RESAMPLE PARAM NAME and RESAMPLE PARAM
    """
    if not is_valid_resample(nm):
        raise ValueError(f"Unknown resample TI {nm=}")
    return RESAMPLE_PARAM[nm](param)


def parse_resample(ti: dict):
    """
    A resample spec is one or more of
        RESAMPLE_PARAM_NAME: RESAMPLE PARAM
    """
    # print(f"In parse_query_sec")
    if not ti:
        raise ValueError("Resample has no instructions.")
    dct = dict()
    for nm, param in ti.items():
        dct[nm] = parse_resample_ti(nm, param)
    return ResampleColTI(RESAMPLE, dct)


def parse_type(ti: str) -> TypeColTI:
    """
    A type TI is a string.
    """
    return TypeColTI(TYPE, ti)


def parse_name(ti: str) -> NameTI:
    """
    A name TI is a string.
    """
    return NameTI(NAME, ti)


def get_parse_funcs(section: str, cmnds: dict, parse_funcs: dict) -> dict:
    aql_objs = dict()
    for key in cmnds:
        if key not in parse_funcs:
            raise ValueError(f"Invalid command in {section}: {key}")
        aql_objs[key] = parse_funcs[key](cmnds[key])
    return aql_objs


COL_TI = 'col trans inst'
NAME = aent.NAME
TYPE = aent.TYPE
RENAME = aent.RENAME
FORMAT = aent.FORMAT
RESAMPLE = aent.RESAMPLE
COL_TIS = {
    NAME: parse_name,
    TYPE: parse_type,
    RESAMPLE: parse_resample,
    FORMAT: parse_format,
    RENAME: parse_rename
}


def parse_col_TIs(tis: dict) -> AQLDict:
    """
    Col Transformation Instructions are a dictionary of col instructions. So:
        COL_TIS_NAME: COL_TIS_BODY
    """
    # print("In parse_col_TIs")
    col_tis = get_parse_funcs("Column transforms", tis, COL_TIS)
    return ColSpec(COL_TI, col_tis)


def parse_col_spec(col_spec: dict) -> ColSpecs:
    """
    The column spec is a list of column transformation instructions.
    """
    # print("In parse_cols")
    col_tis = []
    for col_ti in col_spec:
        col_tis.append(parse_col_TIs(col_ti))
    return ColSpecs(aent.COLS, col_tis)


def parse_row_cond(ti: str) -> RowCond:
    """
    A row condition is a string.
    """
    return RowCond(aent.ROW_COND, ti)


def parse_row_spec(row_spec: list) -> RowSpec:
    """
    The row spec is a list of row conditions.
    """
    conds = []
    for cond in row_spec:
        conds.append(parse_row_cond(cond))
    return RowSpec(aent.ROWS, conds)


def parse_index_shift(ti: str) -> IndexShift:
    """
    An index shift is a string.
    """
    return IndexShift(aent.SHIFT, ti)


INDEX_TIS = {
    aent.SHIFT: parse_index_shift
}


def parse_index(index_spec: dict) -> AQLDict:
    """
    The index spec is a dictionary of index transformation instructions.
    So one or more of
        INDEX_TRANS_NAME: INDEX_TRANS_BODY
    """
    # print(f"In parse_index {index_spec}")
    commands = get_parse_funcs("Index section", index_spec, INDEX_TIS)
    return IndexSpec(aent.INDEX, commands)


def parse_source_id(dsrc_id: str) -> aent.SourceID:
    """
    The api id is a string
    """
    return aent.SourceID(aent.ID, dsrc_id)


QUERY_SPECS = {
    aent.ID: parse_source_id,
    aent.INDEX: parse_index,
    aent.ROWS: parse_row_spec,
    aent.COLS: parse_col_spec,
}


def parse_query_spec(spec_nm: str, spec: dict) -> aent.AQLObject:
    """
    An Query Specification is dictionary with one or more of
        SPEC_NAME: SPEC_BODY
    """
    return QUERY_SPECS[spec_nm](spec)


def parse_query_sec(query_specs: dict) -> AQLQuery:
    """
    An Query Section is comprised of one or more Query Specifications
    """
    if not query_specs:
        raise ValueError("Query contains no query information.")
    dct = dict()
    for spec_nm, spec in query_specs.items():
        dct[spec_nm] = parse_query_spec(spec_nm, spec)
    return AQLQuery(aent.QUERY, dct)


def parse_queries(section: list) -> AQLList:
    """
    The Queries Section is a list of of zero or more Query Sections.
    """
    if not section:
        return AQLQueries(aent.QUERIES, [aent.AQLObject(None)])
    query_secs = []
    for spec in section:
        query_secs.append(parse_query_sec(spec))
    return AQLQueries(aent.QUERIES, query_secs)


def parse_origin(feature: str) -> aent.AQLObject:
    """
    The origin is a string.
    """
    return aent.AQLObject(feature)


def parse_freq(feature: str) -> aent.AQLObject:
    """
    The frequency is a string.
    """
    return aent.AQLObject(feature)


FREQ = aent.FREQ
ORIGIN = aent.ORIGIN
FEATURES = {
    FREQ: parse_freq,
    ORIGIN: parse_origin
}


def parse_feature(name: str, feature: Union[str, dict]) -> aent.AQLObject:
    """
    A feature is a string name and its associated value.
    """
    # print("In parse_feature")
    if name not in FEATURES:
        raise ValueError(f"Unknown feature name: {name}")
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
        return AQLDict(aent.BEFORE_QUERIES, {aent.BEFORE_QUERIES: None})
    dct = dict()
    for nm, feature in section.items():
        dct[nm] = parse_feature(nm, feature)
    return AQLDict(aent.BEFORE_QUERIES, dct)


def parse_consts(section: None) -> AQLDict:
    """
    The consts section merely defines the NO_CHANGE const. So the section
    is merely a null value.
    """
    return AQLDict(aent.CONSTS, {aent.CONSTS: aent.AQLObject(section)})


def parse_section(name: str, section: dict) -> aent.AQLObject:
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
SECTIONS = {
    aent.CONSTS: parse_consts,
    aent.BEFORE_QUERIES: parse_before_queries,
    aent.QUERIES: parse_queries,
    aent.JOIN: parse_join,
    aent.POST_JOIN: parse_post_join
}


def parse_aql(yaml_text: str, **kwargs) -> aent.AQLProg:
    """
    An AQL program consists of zero or more instances of:
        Section
    """
    yaml_prog = load_yaml(yaml_text, **kwargs)
    commands = get_parse_funcs("Section parsing", yaml_prog, SECTIONS)
    return aent.AQLProg(AQL_PROG, commands)


POST_JOIN_INSTR = {
    TITLE: parse_title,
    START: parse_start,
    FILTER: parse_filter,
    ORIENT: parse_orient,
    SORT: parse_sort
}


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
