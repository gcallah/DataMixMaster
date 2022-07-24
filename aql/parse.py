#!/usr/bin/env python3

# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Module for parsing an AQL string into an AQL Program.
"""
import re
import sys
from typing import Union

import yaml

import datasource.sort_order as sord
import report.rpt_params as rparam

from common.log import log_info

import aql.aql_entities as aent
# We are gradually eliminating this section. Instead use `aent.[VAR_NAME]`.
from aql.aql_entities import (
    AQLDict, AQLList, RowJoin, RowJoins, ProgJoin,
    NameTI, FormatColTI,
    RenameColTI, RowCond,
    RowSpec, AQLField,
    AQLQueries
)
# it is OK if we have say one name to use `from`... it is terrible when we
# are using 30!

ASC = sord.ASC
sample_valid_close = aent.sample_valid_close
sample_func = aent.sample_func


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


def parse_label(label: str) -> aent.AQLField:
    return AQLField(LABEL, label)


def parse_closed(closed: str) -> aent.AQLField:
    return aent.Close(CLOSED, closed)


def parse_func(func: str) -> aent.AQLFunc:
    return aent.AQLFunc(FUNC, func)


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
    The args are the name of the resample parameter and its value.
    """
    if not is_valid_resample(nm):
        raise ValueError(f"Unknown resample TI {nm=}")
    return RESAMPLE_PARAM[nm](param)


def parse_resample(resamples: dict):
    """
    A resample spec is one or more of
        RESAMPLE_PARAM_NAME: RESAMPLE PARAM
    """
    # print(f"In parse_query_sect")
    if not resamples:
        raise ValueError("Resample has no instructions.")
    resample_tis = dict()
    for nm, param in resamples.items():
        resample_tis[nm] = parse_resample_ti(nm, param)
    return aent.ResampleColTI(RESAMPLE, resample_tis)


def parse_type(col_type: str) -> aent.TypeColTI:
    """
    A type TI should be a valid column type (see col.py).
    """
    return aent.TypeColTI(TYPE, col_type)


def parse_name(name: str) -> NameTI:
    return NameTI(NAME, name)


def parse_aql_level(level_nm: str, subcomps: dict, parse_funcs: dict) -> dict:
    """
    Given we are at level X of our tokenized YAML, this parses level
    X + 1.
    It returns a dictionary containing the parsed components.
    """
    aql_objs = dict()
    for key in subcomps:
        print(f'in parse_aql_level, {key=}')
        if key not in parse_funcs:
            raise ValueError(f"Invalid component in {level_nm}: {key}")
        aql_objs[key] = parse_funcs[key](subcomps[key])
    return aql_objs


COL_TI = 'col trans inst'
NAME = aent.NAME
TYPE = aent.TYPE
RENAME = aent.RENAME
FORMAT = aent.FORMAT
RESAMPLE = aent.RESAMPLE
COL_PARSERS = {
    NAME: parse_name,
    TYPE: parse_type,
    RESAMPLE: parse_resample,
    FORMAT: parse_format,
    RENAME: parse_rename
}


def parse_col_TIs(subcomps: dict) -> aent.ColSpec:
    """
    Col Transformation Instructions are a dictionary of col instructions. So:
        COL_PARSERS_NAME: COL_PARSERS_ARG
    """
    col_tis = parse_aql_level("Column transforms", subcomps, COL_PARSERS)
    return aent.ColSpec(COL_TI, col_tis)


def parse_col_specs(col_specs: dict) -> aent.ColSpecs:
    """
    The column specs are a list of columns and their respective TIs.
    """
    parsed_specs = []
    for col_tis in col_specs:
        parsed_specs.append(parse_col_TIs(col_tis))
    return aent.ColSpecs(aent.COLS, parsed_specs)


def parse_row_cond(ti: str) -> RowCond:
    return RowCond(aent.ROW_COND, ti)


def parse_row_spec(row_spec: list) -> RowSpec:
    """
    The row spec is a list of row conditions.
    """
    conds = []
    for cond in row_spec:
        conds.append(parse_row_cond(cond))
    return RowSpec(aent.ROWS, conds)


def parse_index_shift(shift: str) -> aent.IndexShift:
    """
    An index shift is a string.
    """
    return aent.IndexShift(aent.SHIFT, shift)


INDEX_PARSERS = {
    aent.SHIFT: parse_index_shift
}


def parse_index_spec(index_spec: dict) -> AQLDict:
    """
    The index spec is a dictionary of index transformation instructions.
    So one or more of
        INDEX_TRANS_NAME: INDEX_TRANS_ARG
    """
    # print(f"In parse_index {index_spec}")
    sub_components = parse_aql_level("Index section", index_spec,
                                     INDEX_PARSERS)
    return aent.IndexSpec(aent.INDEX, sub_components)


def parse_source_id(dsrc_id: str) -> aent.SourceID:
    """
    The dsrc_id identifies a data source.
    """
    return aent.SourceID(aent.ID, dsrc_id)


QUERY_PARSERS = {
    aent.ID: parse_source_id,
    aent.INDEX: parse_index_spec,
    aent.ROWS: parse_row_spec,
    aent.COLS: parse_col_specs,
}
TEST_QUERY_SPEC_NM = aent.ID
TEST_QUERY_SPEC_VAL = 'SOME_API_ID'
TEST_QUERY_SECT = {TEST_QUERY_SPEC_NM: TEST_QUERY_SPEC_VAL}
TEST_QUERIES_SECT = [{TEST_QUERY_SPEC_NM: TEST_QUERY_SPEC_VAL}]


def parse_query_spec(spec_nm: str, spec) -> aent.AQLObject:
    """
    An Query Specification is dictionary with one or more of
        SPEC_NAME: SPEC_BODY
    """
    if spec_nm not in QUERY_PARSERS:
        raise ValueError(f'Bad query specification: {spec_nm=}')
    return QUERY_PARSERS[spec_nm](spec)


def parse_query_sect(query_specs: dict) -> aent.AQLQuery:
    """
    An Query Section is comprised of one or more Query Specifications
    """
    if not query_specs:
        raise ValueError("Query contains no query information.")
    parsed_specs = dict()
    for spec_nm, spec in query_specs.items():
        parsed_specs[spec_nm] = parse_query_spec(spec_nm, spec)
    return aent.AQLQuery(aent.QUERY, parsed_specs)


def parse_queries(section: list) -> AQLList:
    """
    The Queries Section is a list of of zero or more Query Sections.
    """
    if not section:
        return AQLQueries(aent.QUERIES, [aent.AQLObject(None)])
    if not isinstance(section, list):
        raise TypeError(f'Bad type in parse_queries: {section=}')
    query_sects = []
    for spec in section:
        query_sects.append(parse_query_sect(spec))
    return AQLQueries(aent.QUERIES, query_sects)


FREQ = aent.FREQ
ORIGIN = aent.ORIGIN


def parse_origin(origin: str) -> aent.AQLField:
    return aent.AQLField(ORIGIN, origin)


def parse_freq(freq: str) -> aent.AQLField:
    return aent.AQLField(FREQ, freq)


RPT_PARAMS = {
    FREQ: parse_freq,
    ORIGIN: parse_origin
}


def parse_rpt_param(name: str, rpt_param: Union[str, dict]) -> aent.AQLObject:
    """
    A rpt_param is a string name and its associated value.
    """
    # print("In parse_rpt_param")
    if name not in RPT_PARAMS:
        raise ValueError(f"Unknown rpt_param name: {name}")
    return RPT_PARAMS[name](rpt_param)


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
    for nm, rpt_param in section.items():
        dct[nm] = parse_rpt_param(nm, rpt_param)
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
    return SECTION_PARSERS[name](section)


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
SECTION_PARSERS = {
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
    sub_components = parse_aql_level("Section parsing", yaml_prog,
                                     SECTION_PARSERS)
    return aent.AQLProg(AQL_PROG, sub_components)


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
