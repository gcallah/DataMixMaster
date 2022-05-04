# Copyright © 2021 API MixMaster LLC. All rights reserved.

import os
from pathlib import Path

import pytest

import datasource.stype as styp

from aql.aql_entities import AQLDict, AQLObject
from aql.parse import (
    parse_aql, load_yaml, parse_before_queries,
    BEFORE_QUERIES, FREQ, COLS, QUERIES, ID, CONSTS, NAME, TYPE, FUNC
)
from exceptions.exceptions import BadQueryError

"""
Tests parse.py
"""
AQL_DIR = os.getenv("AQL_DIR", default="aql")
SAMPLES_DIR = "yaml_samples"


def test_full_before_queries():
    """
    Test that we can parse a before-queries section that has all the fields we
    support.
    """
    section = dict(freq=styp.WEEKLY, origin='2020-02-01')
    res = parse_before_queries(section)
    assert res == AQLDict(
        BEFORE_QUERIES,
        dict(freq=AQLObject(styp.WEEKLY),
             origin=AQLObject('2020-02-01'))
    )


def test_unknown_before_queries_field():
    """
    Test that we raise an error if before-queries section has a key we
    don't support.
    """
    section = dict(freq=styp.WEEKLY, origin='2020-02-01',
                   unknown='whoops')
    with pytest.raises(BadQueryError):
        parse_before_queries(section)


def test_yaml_params():
    """
    Test that we can load a yaml str with parameters.

    In particular we test four ways a parameter may be loaded:
    (1) A parameter (no default) is given. It is replaced by an ENV var.
    (2) A parameter with default is given. It is replaced by an ENV var.
    (3) A parameter (no default) is given. There is no matching ENV var, and
    it is replaced by "null".
    (4) A parameter with default is given. There is no matching ENV var, and
    it is replaced by the default.
    """
    yaml_str = '''
    consts:
      &NO_CHANGE null

    before-queries:
        freq: ${FREQ:2Y}

    queries:
      - id: ${API_1}
        cols:
          - name: ${COL:col 1}
            type: ${TYPE}
            func: ${NO_VAL:mean}
      - id: 14
    '''
    kwargs = {'API_1': '999', 'FREQ': styp.DAILY}
    d = load_yaml(yaml_str, **kwargs)
    assert d == {
        CONSTS: None,
        BEFORE_QUERIES: {
            FREQ: styp.DAILY
        },
        QUERIES: [
            {ID: 999,
             COLS: [
                 {
                     NAME: 'col 1',
                     TYPE: None,
                     FUNC: 'mean'
                 }
             ]},
            {ID: 14
             }
        ]
    }


def test_yaml_samples():
    """
    Parse all yaml sample files to make sure none raise an Exception.
    """
    dir_path = Path(AQL_DIR) / SAMPLES_DIR
    for file in dir_path.glob('*.yaml'):
        parse_aql(file.read_text())
