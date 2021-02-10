# Copyright © 2021 API MixMaster LLC. All rights reserved.

"""
Tests load_yaml.py.
"""

from aql.constants import (
    CONSTS, FREQ, QUERIES, BEFORE_QUERIES, ID, NAME,
    COLS, TYPE, FUNC
)
from aql.parse.load_yaml import load_yaml


def test_params():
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
    kwargs = {'API_1': '999', 'FREQ': '1D'}
    d = load_yaml(yaml_str, **kwargs)
    assert d == {
        CONSTS: None,
        BEFORE_QUERIES: {
            FREQ: '1D'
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
