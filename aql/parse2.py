#!/usr/bin/python3

# Copyright © 2021 API MixMaster LLC. All rights reserved.

import sys
import re
import yaml

from aql.aql_obj import AQLProg, APISec, JoinSec, TargetSec
from exceptions.exceptions import BadQueryError

TARGET = 'target'
FREQ = 'freq'
COLS = 'cols'
APIS = 'APIs'
CONSTS = 'consts'
NAMES = 'names'
TYPE = 'type'
FUNC = 'func'
RENAME = 'rename'
JOIN = 'join'


def no_op(section):
    print("In no_op")
    return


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


TARGETS = {
    FREQ: no_op,
}


def parse_feature(name, section):
    """
    A feature is a name and its associated value.
    """
    print("In parse_target")
    if name not in TARGETS:
        raise BadQueryError(f"Unknown feature name: {name}")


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
    for feature in section:
        parse_feature(feature, section[feature])
    return TargetSec(section.get('freq'))


def parse_api(section):
    """
    An API section consists of zero or more:
        API_ID:
          [RowSec]
          [ColSec]
          [IndexSec]
    """
    print("In proc_api")
    api_secs = []
    for api_id in section:
        api_sec = APISec(api_id)
        # api_section +=
        parse_TIs(section[api_id])
        api_secs.append(api_sec)
    return api_secs


SECTIONS = {
    APIS: parse_api,
    TARGET: parse_target,
    CONSTS: no_op,
}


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


def load_yaml(yaml_str: str, **kwargs):
    """
    Safely load a yaml program from str param.
    """
    yaml_str = _load_env_vars(yaml_str, **kwargs)

    # per pyyaml's warning, we load using safe_load:
    # https://github.com/yaml/pyyaml/wiki/PyYAML-yaml.load(input)-Deprecation
    return yaml.safe_load(yaml_str)


def add_sec(aql_exe, sec_nm, sec):
    """
    Add a section to the appropriate field in the AQL program.
    """
    if sec_nm == APIS:
        aql_exe.sources = sec
    elif sec_nm == TARGET:
        aql_exe.target = sec


def parse_aql(yaml_text):
    """
    An AQL program consists of zero or more instances of:
        Section
    """
    # initialize no_op program
    aql_exe = AQLProg(
        sources=[],
        join=JoinSec()
    )
    yaml_prog = load_yaml(yaml_text)
    for sec_nm, sec in yaml_prog.items():
        parsed_sec = parse_section(sec_nm, sec)
        add_sec(aql_exe, sec_nm, parsed_sec)
    return aql_exe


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


def main():
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} [yaml_file]")
        return
    yaml_file = open(sys.argv[1], "r")
    yaml_text = yaml_file.read()
    parse_aql(yaml_text)


if __name__ == "__main__":
    main()
