#!/usr/bin/env python3

# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Module for parsing an AQL string into an AQL Program.
"""
import re
import sys

import yaml

from common.log import log_info

import aql.aql_entities as aent
import aql.aql_prog as aqlp
import aql.aql_post_join as apj
import aql.aql_query as aqry
import aql.before_queries as bqry
import aql.col_transforms as ctrn

sample_valid_close = aent.sample_valid_close

FREQ = bqry.FREQ
ORIGIN = bqry.ORIGIN
NAME = aent.NAME
RENAME = ctrn.RENAME


def parse_consts(section: None) -> aent.AQLDict:
    """
    The consts section merely defines the NO_CHANGE const. So the section
    is merely a null value.
    """
    return aent.AQLDict(aqlp.CONSTS, {aqlp.CONSTS: aent.AQLObject(section)})


def replace_var_w_no_default(yaml_str: str, **kwargs) -> str:
    """
    Expressions of the form ${VAR} are replaced by the kwargs variable
    VAR or 'null' if VAR is not set.
    """
    pattern = re.compile(r'.*?\${(\w+)}.*?')
    matches = pattern.findall(yaml_str)
    for m in matches:
        yaml_str = yaml_str.replace(
            f'${{{m}}}', kwargs.get(m, 'null')
        )
    return yaml_str


def replace_var_w_default(yaml_str: str, **kwargs):
    """
    Expressions of the form ${VAR:<default>} are replaced by the
    kwargs variable VAR or <default> if VAR is not set.
    """
    pattern = re.compile(r'''.*?\${(\w+):(['"]?(\w|\s)+['"]?)}.*?''')
    matches = pattern.findall(yaml_str)
    for m in matches:
        key = m[0]
        default = m[1]
        yaml_str = yaml_str.replace(
            f'${{{key}:{default}}}', kwargs.get(key, default)
        )
    return yaml_str


def load_vars(yaml_str: str, **kwargs):
    """
    Load yaml vars into yaml string.
    """
    yaml_str = replace_var_w_no_default(yaml_str, **kwargs)
    yaml_str = replace_var_w_default(yaml_str, **kwargs)
    return yaml_str


def load_yaml(yaml_str: str, **kwargs):
    """
    Safely load a yaml program from str param.
    """
    yaml_str = load_vars(yaml_str, **kwargs)
    # per pyyaml's warning, we load using safe_load:
    # https://github.com/yaml/pyyaml/wiki/PyYAML-yaml.load(input)-Deprecation
    return yaml.safe_load(yaml_str)


SECTION_PARSERS = {
    aqlp.CONSTS: parse_consts,
    aqlp.BEFORE_QUERIES: bqry.parse_before_queries,
    aqry.QUERIES: aqry.parse_queries,
    aqlp.POST_JOIN: apj.parse_post_join
}


def parse_aql(yaml_text: str, **kwargs) -> aqlp.AQLProg:
    """
    An AQL program consists of zero or more instances of:
        Section
    """
    yaml_prog = load_yaml(yaml_text, **kwargs)
    sub_components = aent.parse_aql_level("Section parsing", yaml_prog,
                                          SECTION_PARSERS)
    return aqlp.AQLProg(sub_components)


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
