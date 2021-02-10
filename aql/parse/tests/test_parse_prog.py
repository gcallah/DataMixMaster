# Copyright © 2021 API MixMaster LLC. All rights reserved.
import os
from pathlib import Path

import pytest

from aql.obj.base import AQLObject, AQLDict
from aql.parse.parse_prog import parse_aql
from aql.constants import AQL_PROG, NO_CHANGE

"""
Module is for testing parse_prog.py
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
