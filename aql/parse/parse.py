#!/usr/bin/env python3

# Copyright © 2021 API MixMaster LLC. All rights reserved.

import sys
import re

import yaml

from aql.aql_obj import (
    AQLObject, AQLDict, AQLList, OrderedAQLDict
)
from aql.common import (
    AQL_PROG, BEFORE_QUERIES, ROWS, QUERIES, CONSTS, JOIN,
    TITLE, ROW_JOINS, ROW_JOIN
)
from aql.parse.before_queries import parse_before_queries
from aql.parse.consts import parse_consts
from aql.parse.join import parse_row_joins
from aql.parse.queries import parse_queries
from exceptions.exceptions import BadQueryError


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


def parse_title(section: str) -> AQLDict:
    """
    The title section is a string.
    """
    return AQLDict(TITLE, {TITLE: AQLObject(section)})


DEFAULT_PROG_EXEC_ORDER = [BEFORE_QUERIES, QUERIES, ROW_JOINS, TITLE]

SECTIONS = {
    CONSTS: parse_consts,
    BEFORE_QUERIES: parse_before_queries,
    QUERIES: parse_queries,
    ROW_JOINS: parse_row_joins,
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
    return OrderedAQLDict(
        name=AQL_PROG,
        dct=dct,
        order=DEFAULT_PROG_EXEC_ORDER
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
