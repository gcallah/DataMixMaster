#!/usr/bin/env python3

# Copyright © 2021 API MixMaster LLC. All rights reserved.

import sys
import re
from typing import Union, Optional

import yaml

from aql.aql_obj import AQLObject, AQLDict, AQLList
from exceptions.exceptions import BadQueryError

AQL_PROG = 'AQL program'
NO_CHANGE = 'NO_CHANGE'
TARGET = 'target'
FREQ = 'freq'
COLS = 'cols'
ROWS = 'rows'
INDEX = 'index'
APIS = 'APIs'
API = 'API'
ID = 'id'
CONSTS = 'consts'
NAME = 'name'
TYPE = 'type'
FUNC = 'func'
RENAME = 'rename'
JOIN = 'join'
COND = 'cond'
SHIFT = 'shift'
ORIGIN = 'origin'
START = 'start'
CLOSED = 'closed'
LABEL = 'label'
COL_TI = 'col trans inst'
ROW_TI = 'row trans inst'
FORMAT = 'format'
TITLE = 'title'
ROW_JOINS = 'row_joins'
ROW_JOIN = 'row_join'


def load_yaml(yaml_str: str, **kwargs):
    """
    Safely load a yaml program from str param.
    """
    yaml_str = _load_env_vars(yaml_str, **kwargs)

    # per pyyaml's warning, we load using safe_load:
    # https://github.com/yaml/pyyaml/wiki/PyYAML-yaml.load(input)-Deprecation
    return yaml.safe_load(yaml_str)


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


def no_op(section) -> AQLObject:
    print("In no_op")
    return AQLObject(None)


def parse_name(ti: str) -> AQLDict:
    """
    A name TI is a string.
    """
    return AQLDict(NAME, {NAME: AQLObject(ti)})


def parse_type(ti: str) -> AQLDict:
    """
    A type TI is a string.
    """
    return AQLDict(TYPE, {TYPE: AQLObject(ti)})


def parse_func(ti: str) -> AQLDict:
    """
    A func TI is a string.
    """
    return AQLDict(FUNC, {FUNC: AQLObject(ti)})


def parse_closed(ti: str) -> AQLDict:
    """
    A closed TI is a string.
    """
    return AQLDict(CLOSED, {CLOSED: AQLObject(ti)})


def parse_label(ti: str) -> AQLDict:
    """
    A label TI is a string.
    """
    return AQLDict(LABEL, {LABEL: AQLObject(ti)})


def parse_format(ti: str) -> AQLDict:
    """
    A format TI is a string.
    """
    return AQLDict(FORMAT, {FORMAT: AQLObject(ti)})


def parse_rename(ti: str) -> AQLDict:
    """
    A rename TI is a string.
    """
    return AQLDict(RENAME, {RENAME: AQLObject(ti)})


COL_TIS = {
    NAME: parse_name,
    TYPE: parse_type,
    FUNC: parse_func,
    CLOSED: parse_closed,
    LABEL: parse_label,
    FORMAT: parse_format,
    RENAME: parse_rename
}


def parse_col_TIs(ti: dict) -> AQLDict:
    """
    Col Transformation Instructions are a dictionary of col instructions. So:
        COL_TIS_NAME: COL_TIS_BODY
    """
    print("In parse_col_TIs")
    dct = dict()
    for key in ti:
        if key not in COL_TIS:
            raise BadQueryError(f"Invalid column transformation: {key}")
        dct[key] = COL_TIS[key](ti[key])
    return AQLDict(COL_TI, dct)


def parse_col_spec(col_spec: dict) -> AQLList:
    """
    The column spec is a list of column transformation instructions.
    """
    print("In parse_cols")
    lst = []
    for elm in col_spec:
        lst.append(parse_col_TIs(elm))
    return AQLList(COLS, lst)


def parse_row_cond(ti: str) -> AQLDict:
    """
    A row condition is a string.
    """
    print("In cond")
    return AQLDict(COND, {COND: AQLObject(ti)})


ROW_TIS = {
    COND: parse_row_cond
}


def parse_row_TIs(ti: dict) -> AQLDict:
    """
    Row Transformation Instructions are a dictionary of row instructions. So:
        ROW_TIS_NAME: ROW_TIS_BODY
    """
    print("In parse_row_TIs")
    dct = dict()
    for key in ti:
        if key not in ROW_TIS:
            raise BadQueryError(f"Invalid row transformation: {key}")
        dct[key] = ROW_TIS[key](ti[key])
    return AQLDict(ROW_TI, dct)


def parse_row_spec(row_spec: list) -> AQLList:
    """
    The row spec is a list of row transformation instructions.
    """
    print("In parse_rows")
    lst = []
    for elm in row_spec:
        lst.append(parse_row_TIs(elm))
    return AQLList(ROWS, lst)


def parse_index_shift(ti: str) -> AQLDict:
    """
    An index shift is a string.
    """
    print(f"In parse_shift {ti}")
    return AQLDict(SHIFT, {SHIFT: AQLObject(ti)})


INDEX_TIS = {
    SHIFT: parse_index_shift
}


def parse_index(index_spec: dict) -> AQLDict:
    """
    The index spec is a dictionary of index transformation instructions.
    So one or more of
        INDEX_TRANS_NAME: INDEX_TRANS_BODY
    """
    print(f"In parse_index {index_spec}")
    dct = dict()
    for nm, ti in index_spec.items():
        if nm not in INDEX_TIS:
            raise BadQueryError(f"Invalid index transformation: {nm}")
        dct[nm] = INDEX_TIS[nm](ti)
    return AQLDict(INDEX, dct)


def parse_api_id(id_spec: str) -> AQLDict:
    """
    The api id section is a map "id": <id>.
    """
    return AQLDict(ID, {ID: AQLObject(id_spec)})


API_SPECS = {
    COLS: parse_col_spec,
    ROWS: parse_row_spec,
    INDEX: parse_index,
    ID: parse_api_id
}


def parse_api_spec(spec_nm: str, spec: dict) -> AQLObject:
    """
    An API SPEC is dictionary with one or more of
        SPEC_NAME: SPEC_BODY
    """
    print(f"In parse_api_spec")
    if spec_nm not in API_SPECS:
        raise BadQueryError(f"Unknown api spec name: {spec_nm}")
    print(f"Recognized api spec {spec_nm}")
    return API_SPECS[spec_nm](spec)


def parse_api_sec(api_spec: dict) -> AQLDict:
    """
    An API Section is comprised of one or more API_SPEC
    """
    print(f"In parse_api")
    if not api_spec:
        raise BadQueryError("Query contains API with no specs.")
    dct = dict()
    for spec_nm, spec in api_spec.items():
        dct[spec_nm] = parse_api_spec(spec_nm, spec)
    return AQLDict(API, dct)


def parse_apis(section: list) -> AQLList:
    """
    An APIs section is a list of of zero or more API sections.
    """
    print(f"In parse_apis {section}")
    if not section:
        return AQLList(APIS, [AQLObject(None)])
    api_secs = []
    for api_spec in section:
        api_secs.append(parse_api_sec(api_spec))
    return AQLList(
        name=APIS,
        lst=api_secs
    )


def parse_freq(nm: str, feature: str) -> AQLDict:
    """
    The target frequency is
        "target": string
    """
    return AQLDict(FREQ, {nm: AQLObject(feature)})


def parse_origin(nm: str, feature: str) -> AQLDict:
    """
    The target origin is
        "origin": string
    """
    return AQLDict(ORIGIN, {nm: AQLObject(feature)})


def parse_start(nm: str, feature: str) -> AQLDict:
    """
    The target start is
        "start": string
    """
    return AQLDict(START, {nm: AQLObject(feature)})


FEATURES = {
    FREQ: parse_freq,
    ORIGIN: parse_origin,
    START: parse_start
}


def parse_feature(name: str, feature: Union[str, dict]) -> AQLObject:
    """
    A feature is a string name and its associated value.
    """
    print("In parse_target")
    if name not in FEATURES:
        raise BadQueryError(f"Unknown feature name: {name}")
    return FEATURES[name](name, feature)


def parse_target(section: dict) -> AQLDict:
    """
    An AQL section consists of
    target:
        (1) None
        or
        (2) One or more of:
            FeatureName: FeatureBody
    """
    print("In parse_target")
    if not section:
        return AQLDict(TARGET, {TARGET: None})
    dct = dict()
    for nm, feature in section.items():
        dct[nm] = parse_feature(nm, feature)
    return AQLDict(TARGET, dct)


def parse_consts(section: None) -> AQLDict:
    """
    The consts section merely defines the NO_CHANGE const. So the section
    is merely a null value.
    """
    return AQLDict(CONSTS, {CONSTS: AQLObject(section)})


def parse_title(section: str) -> AQLDict:
    """
    The title section is a string.
    """
    return AQLDict(TITLE, {TITLE: AQLObject(section)})


def parse_row_join(lst):
    """
    A row join section is a list of API_IDs.
    """
    return AQLList(ROW_JOIN, [AQLObject(o) for o in lst])


def parse_row_joins(section: list) -> AQLList:
    """
    A row joins section is a list of "row join"s.
    """
    lst = []
    for elm in section:
        lst.append(parse_row_join(elm))
    return AQLList(ROW_JOINS, lst)


JOIN_INSTR = {
    APIS: parse_apis,
    ROWS: parse_row_joins
}


def parse_join_instr(nm, join_instr):
    if nm not in JOIN_INSTR:
        raise BadQueryError(f"Unknown join instruction: {nm}")
    return JOIN_INSTR[nm](join_instr)


def parse_join(section) -> AQLDict:
    """
    A join section is a dictionary of join instructions.
    """
    print("In parse_join")
    if not section:
        return AQLDict(JOIN, {JOIN: None})
    dct = dict()
    for nm, feature in section.items():
        dct[nm] = parse_join_instr(nm, feature)
    return AQLDict(JOIN, dct)


SECTIONS = {
    APIS: parse_apis,
    ROW_JOINS: parse_row_joins,
    TARGET: parse_target,
    CONSTS: parse_consts,
    TITLE: parse_title
}


def parse_section(name: str, section: dict) -> AQLObject:
    """
    An AQL section consists of one or more of:
        SectionName: SectionBody
    """
    if name not in SECTIONS:
        raise BadQueryError(f"Unknown section name: {name}")
    print(f"Recognized section {name}")
    return SECTIONS[name](section)


def parse_aql(yaml_text: str) -> AQLDict:
    """
    An AQL program consists of zero or more instances of:
        Section
    """
    yaml_prog = load_yaml(yaml_text)
    dct = dict()
    for nm, sec in yaml_prog.items():
        dct[nm] = parse_section(nm, sec)
    return AQLDict(
        name=AQL_PROG,
        dct=dct
    )


def main():
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} [yaml_file]")
        return
    yaml_file = open(sys.argv[1], "r")
    yaml_text = yaml_file.read()
    aql = parse_aql(yaml_text)
    aql.pretty_print()


if __name__ == "__main__":
    main()
