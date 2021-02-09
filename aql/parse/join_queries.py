# Copyright © 2021 API MixMaster LLC. All rights reserved.

"""
Module for parsing the join section of an AQL query.
"""

from aql.obj.join_queries import AQLJoin, AQLRowJoins, AQLRowJoin
from aql.obj.base import AQLObject, AQLList
from aql.constants import ROW_JOINS, ROW_JOIN, JOIN_QUERIES
from exceptions.exceptions import BadQueryError


def parse_row_join(lst):
    """
    A row join section is a list of QUERY_IDs.
    """
    print("In parse_row_join")
    return AQLRowJoin(ROW_JOIN, [AQLObject(o) for o in lst])


def parse_row_joins(spec: list) -> AQLList:
    """
    A row joins section is a list of "row join"s.
    """
    print("In parse_row_joins")
    lst = []
    for elm in spec:
        lst.append(parse_row_join(elm))
    return AQLRowJoins(ROW_JOINS, lst)


DEF_JOIN_QUERIES_ORD = [ROW_JOINS]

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


def parse_join_queries(section: dict):
    """
    A join query is
        "join-queries"
    followed by one or more
        JOIN_SPEC_NM: JOIN_SPEC
    """
    print("In parse_join_queries")
    if not section:
        raise BadQueryError(f"join-queries contains no join spec.")
    dct = dict()
    for nm, spec in section.items():
        dct[nm] = parse_join_spec(nm, spec)
    return AQLJoin(
        JOIN_QUERIES,
        dct=dct,
        order=DEF_JOIN_QUERIES_ORD
    )
