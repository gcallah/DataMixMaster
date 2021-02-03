# Copyright © 2021 API MixMaster LLC. All rights reserved.
import os
from pathlib import Path

import pytest

from aql.aql_obj import AQLDict, AQLObject
from aql.parse.parse import parse_aql
from aql.common import AQL_PROG, NO_CHANGE

"""
Module is for testing our parsing of AQL queries into AQL Programs.
"""

AQL_DIR = os.getenv("AQL_DIR", default="aql")
SAMPLES_DIR = "yaml_samples"


def test_yaml_samples():
    """
    Parse all yaml sample files to make sure none raise an Exception.
    """
    dir_path = Path(AQL_DIR) / SAMPLES_DIR
    for file in dir_path.glob('*.yaml'):
        parse_aql(file.read_text())


@pytest.mark.skip("Skip this test until AQLObjs have __eq__ defined.")
def test_no_change_sources():
    query = """
    consts:
      &NO_CHANGE null

    APIs:
      "0": *NO_CHANGE
      "1": *NO_CHANGE
    """

    aql_prog = parse_aql(query)

    assert aql_prog == AQLDict(
        name=AQL_PROG,
        dct=dict(
            consts=AQLDict(NO_CHANGE, AQLObject(None)),
            apis=[AQLDict("API 0", dct=dict()),
                  AQLDict("API 1", dct=dict())],
        )
    )


@pytest.mark.skip("Skip this test until parse2 is ready for it.")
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

    # assert aql_prog == AQLProg(
    #     target=TargetSec(freq='1D'),
    #     sources=[APISec("0")],
    #     join=JoinSec()
    # )
