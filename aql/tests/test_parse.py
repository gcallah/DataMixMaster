# Copyright © 2021 API MixMaster LLC. All rights reserved.
"""
Tests for parse.py
"""

import os
from pathlib import Path

import pytest

import datasource.freq as frq

import aql.aql_entities as aent
import aql.aql_prog as aqlp
import aql.aql_post_join as apj
import aql.aql_query as aqry
import aql.col_transforms as ctrn
import aql.parse as prs

AQL_DIR = os.getenv("AQL_DIR", default="aql")
SAMPLES_DIR = "yaml_samples"

TEST_NAME = 'parse test'

TEST_SHIFT = '1D'

GOOD_YAML = """
---
 doe: "a deer, a female deer"
 ray: "a drop of golden sun"
 pi: 3.14159
 xmas: true
 french-hens: 3
 calling-birds:
   - huey
   - dewey
   - louie
   - fred
"""


def test_replace_var_w_no_default():
    yaml = '${X}'
    yaml = prs.replace_var_w_no_default(yaml, **{'X': 'Y'})
    assert yaml == 'Y'


def test_replace_var_w_default_var_exists():
    yaml = '${X:Z}'
    yaml = prs.replace_var_w_default(yaml, **{'X': 'Y'})
    assert yaml == 'Y'


def test_replace_var_w_default_var_not_exists():
    yaml = '${X:Z}'
    yaml = prs.replace_var_w_default(yaml, **{})
    assert yaml == 'Z'


def test_load_vars():
    yaml = '${X:Z}${A}'
    yaml = prs.load_vars(yaml, **{'A': 'B'})
    assert yaml == 'ZB'


def test_load_yaml():
    assert prs.load_yaml(GOOD_YAML) is not None


VALID_YAML = '''
consts:
  &NO_CHANGE null

queries:
  - "id": 15
  - "id": 16
'''


def test_parse_aql():
    assert isinstance(prs.parse_aql(VALID_YAML, **{}), aqlp.AQLProg)


def test_yaml_samples():
    """
    Parse all yaml sample files to make sure none raise an Exception.
    """
    dir_path = Path(AQL_DIR) / SAMPLES_DIR
    for file in dir_path.glob('*.yaml'):
        prs.parse_aql(file.read_text())
