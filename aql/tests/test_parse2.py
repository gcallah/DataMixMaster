# Copyright © 2021 API MixMaster LLC. All rights reserved.
from aql.aql_obj import AQLProg, APISec, JoinSec
from aql.parse2 import parse_aql
"""
Module is for testing our parsing of AQL queries into AQL Programs.
"""


def test_sources():
    query = """
    consts:
      &NO_CHANGE null
    
    APIs:
      "0": *NO_CHANGE
    """

    aql_prog = parse_aql(query)

    assert aql_prog == AQLProg(
        sources=[APISec("0")],
        join=JoinSec()
    )
