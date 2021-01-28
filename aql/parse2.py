#!/usr/bin/env python3

# Copyright © 2021 API MixMaster LLC. All rights reserved.

import sys
import re
import yaml

from aql.aql_obj2 import AQLObject, AQLDict, AQLList
from exceptions.exceptions import BadQueryError

AQL_PROG = 'AQL program'
NO_CHANGE = 'NO_CHANGE'
TARGET = 'target'
FREQ = 'freq'
COLS = 'cols'
ROWS = 'rows'
INDEX = 'index'
APIS = 'APIs'
CONSTS = 'consts'
NAMES = 'names'
TYPE = 'type'
FUNC = 'func'
RENAME = 'rename'
JOIN = 'join'


def load_yaml(yaml_str: str, **kwargs):
    """
    Safely load a yaml program from str param.
    """
    yaml_str = _load_env_vars(yaml_str, **kwargs)

    # per pyyaml's warning, we load using safe_load:
    # https://github.com/yaml/pyyaml/wiki/PyYAML-yaml.load(input)-Deprecation
    return yaml.safe_load(yaml_str)


def _load_env_vars(yaml_str, **kwargs):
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


def no_op(section):
    print("In no_op")
    pass


TIS = {
    COLS: no_op,
}


def parse_TIs(ti_dict):
    """
    Transformation instructions come as either as None or as a dictionary:

    If None, that signifies nothing should be done to transform the DataSet's
    columns

    If not None, the dictionary may have the following keys and values:
        names: (required) <a list of the names of columns to transform>
        [type: <the datatype of the columns to be transformed>]
        [func: <the function applied when resampling a DataSet>]
        [rename: <a map that defines which columns should be renamed to what>]
    """
    TIs = []
    if ti_dict:
        for ti_name in ti_dict:
            if ti_name not in TIS:
                raise BadQueryError(f"Invalid transformation: {ti_name}")
            TIs.append("This will be a TI object!")
    return TIs


def parse_cols(section):
    print("In parse_cols")
    # parse_TIs(section[api_id])
    return AQLObject('cols')


def parse_rows(section):
    print("In parse_rows")
    return AQLObject('rows')


def parse_index(section):
    print("In parse_index")
    return AQLObject('index')


API_SPECS = {
    COLS: parse_cols,
    ROWS: parse_rows,
    INDEX: parse_index
}


def parse_api_spec(spec_nm, spec):
    print(f"In parse_api_spec")
    if spec_nm not in API_SPECS:
        raise BadQueryError(f"Unknown api spec name: {spec_nm}")
    print(f"Recognized api spec {spec_nm}")
    return API_SPECS[spec_nm](spec)


def parse_api(api_id, api_spec) -> AQLDict:
    """
    An API is comprised of either
    (1) API_ID: None
    or
    (2) API_ID:
          [ROW_SPEC]
          [COL_SPEC]
          [INDEX_SPEC]
    """
    print(f"In parse_api")
    if not api_spec:
        return AQLDict(api_id, {api_id: AQLObject(None)})
    dct = dict()
    for spec_nm, spec in api_spec.items():
        dct[spec_nm] = parse_api_spec(spec_nm, spec)
    return AQLDict(api_id, dct)


def parse_apis(section) -> AQLDict:
    """
    An API section consists of zero or more:
        API_ID: [API_Specification... API Specification]
    """
    print(f"In parse_apis {section}")
    if not section:
        return AQLDict(APIS, {APIS: AQLObject(None)})
    api_secs = dict()
    for api_id, api_spec in section.items():
        api_secs[api_id] = parse_api(api_id, api_spec)
    return AQLDict(
        name=APIS,
        dct=api_secs
    )


def parse_freq(nm, feature):
    return AQLDict(nm, {nm: AQLObject(feature)})


TARGETS = {
    FREQ: parse_freq,
}


def parse_feature(name, feature):
    """
    A feature is a name and its associated value.
    """
    print("In parse_target")
    if name not in TARGETS:
        raise BadQueryError(f"Unknown feature name: {name}")
    return TARGETS[name](name, feature)


def parse_target(section):
    """
    A target section is either None or a dictionary. If None, the result
    DataSets will not be changed to conform to any of the fields the target
    describes.

    If not None, the dictionary may have the following keys anv values:
      freq: the frequency the result DataSet must have
      [origin: a point the result DataSet must have Data for]
      [start: the (inclusive) lower bound for the DataSet's primary key]
    """
    print("In parse_target")
    dct = dict()
    for nm, feature in section.items():
        dct[nm] = parse_feature(nm, feature)
    return AQLDict(TARGET, dct)


def parse_consts(section):
    return AQLDict(CONSTS, {CONSTS: AQLObject(None)})


SECTIONS = {
    APIS: parse_apis,
    TARGET: parse_target,
    CONSTS: parse_consts,
}


def parse_section(name, section):
    """
    An AQL section consists of:
        SectionName:
            SectionBody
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
    for sec_nm, sec in yaml_prog.items():
        dct[sec_nm] = parse_section(sec_nm, sec)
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
