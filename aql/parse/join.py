# Copyright © 2021 API MixMaster LLC. All rights reserved.

"""
Module for parsing the join section of an AQL query.
"""

from aql.aql_obj import AQLList, AQLObject
from aql.common import ROWS, ROW_JOINS, ROW_JOIN


def parse_row_join(lst):
    """
    A row join section is a list of QUERY_IDs.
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
