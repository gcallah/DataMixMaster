# Copyright © 2021 API MixMaster LLC. All rights reserved.
from aql.aql_obj import AQLProg, APISec, JoinSec, TargetSec
from aql.parse2 import parse_aql
"""
Module is for testing our parsing of AQL queries into AQL Programs.
"""


def test_no_change_sources():
    query = """
    consts:
      &NO_CHANGE null
    
    APIs:
      "0": *NO_CHANGE
      "1": *NO_CHANGE
    """

    aql_prog = parse_aql(query)

    print(f'{str(aql_prog)}')

    assert aql_prog == AQLProg(
        sources=[APISec("0"),
                 APISec("1")],
        join=JoinSec()
    )


def test_freq():
    query = """
    consts:
      &NO_CHANGE null
      
    target:
      freq: 1D

    APIs:
        "0": *NO_CHANGE
    """

    aql_prog = parse_aql(query)

    assert aql_prog == AQLProg(
        target=TargetSec(freq='1D'),
        sources=[APISec("0")],
        join=JoinSec()
    )
