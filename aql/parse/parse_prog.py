#!/usr/bin/env python3

# Copyright © 2021 API MixMaster LLC. All rights reserved.

"""
Module for parsing a string representation of an AQL query.
"""

import sys

from aql.obj.aql_prog import AQLProg
from aql.obj.base import AQLObject
from aql.constants import (
    AQL_PROG, BEFORE_QUERIES, QUERIES, CONSTS, ROW_JOINS, JOIN_QUERIES,
    POST_JOIN
)
from aql.parse.before_queries import parse_before_queries
from aql.parse.consts import parse_consts
from aql.parse.join_queries import parse_join_queries
from aql.parse.load_yaml import load_yaml
from aql.parse.post_join import parse_post_join
from aql.parse.queries import parse_queries
from exceptions.exceptions import BadQueryError

DEF_PROG_EXEC_ORD = [BEFORE_QUERIES, QUERIES, ROW_JOINS, POST_JOIN]

SECTIONS = {
    CONSTS: parse_consts,
    BEFORE_QUERIES: parse_before_queries,
    QUERIES: parse_queries,
    JOIN_QUERIES: parse_join_queries,
    POST_JOIN: parse_post_join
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


def parse_aql(yaml_text: str) -> AQLProg:
    """
    An AQL program consists of zero or more instances of:
        Section
    """
    yaml_prog = load_yaml(yaml_text)
    dct = dict()
    for nm, sec in yaml_prog.items():
        dct[nm] = parse_section(nm, sec)
    return AQLProg(
        name=AQL_PROG,
        dct=dct,
        order=DEF_PROG_EXEC_ORD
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
