#!/usr/bin/env python3

# Copyright © 2021 API MixMaster LLC. All rights reserved.

"""
Module for parsing a string representation of an AQL query.
"""

import sys

from aql.aql_obj import (
    AQLObject, AQLDict, OrderedAQLDict
)
from aql.common import (
    AQL_PROG, BEFORE_QUERIES, QUERIES, CONSTS, TITLE, ROW_JOINS, JOIN_QUERIES
)
from aql.parse.before_queries import parse_before_queries
from aql.parse.consts import parse_consts
from aql.parse.join import parse_join_queries
from aql.parse.load_yaml import load_yaml
from aql.parse.queries import parse_queries
from exceptions.exceptions import BadQueryError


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
    JOIN_QUERIES: parse_join_queries,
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
