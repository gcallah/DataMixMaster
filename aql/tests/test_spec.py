# Copyright © 2021 API MixMaster LLC. All rights reserved.

import pytest

from exceptions.exceptions import FileNotFoundErrorWithMsg
from aql.spec import Spec, assemble_spec


def test_unwritten_optional_cols_fields():
    """
    Test that optional cols fields default to None if they aren't present in
    the AQL query.
    """
    yaml_str = '''
    APIs:
      "0":
        cols:
          - names: [a, b]
          - names: [c]
    '''
    spec = Spec.from_yaml_str(yaml_str)

    assert spec.target.freq is None

    api_0_spec = [s for s in spec.api_specs if s.api_id == '0'][0]
    assert api_0_spec.col_specs[0].col_nms == ['a', 'b']
    assert api_0_spec.col_specs[0].type_ is None
    assert api_0_spec.col_specs[0].func is None
    assert api_0_spec.col_specs[0].closed is None
    assert api_0_spec.col_specs[0].label is None

    assert api_0_spec.col_specs[1].col_nms == ['c']
    assert api_0_spec.col_specs[1].type_ is None
    assert api_0_spec.col_specs[1].func is None
    assert api_0_spec.col_specs[1].closed is None
    assert api_0_spec.col_specs[1].label is None


def test_spec_from_yaml_str():
    """
    Test that we can build a Spec from a yaml str.
    """
    yaml_str = '''
    consts:
      &NO_CHANGE null

    target:
        freq: 1Y
        origin: '2020-02-01'
        start: '1012-03-12'

    APIs:
      "0":
        cols:
          - names: [col_1]
            type: float64
            func: mean
            rename:
              col_1: "new name"
            format:
              col_1: ".1%"
        rows:
          - cond: "col_2 == 1"
        index:
          shift: "1D"
        params:
          key1: val1
          key2: val2
      "14": *NO_CHANGE

    row_joins:
        - ["0", "14"]
    '''
    spec = Spec.from_yaml_str(yaml_str)

    assert spec.target.freq == '1Y'
    assert spec.target.origin == '2020-02-01'
    assert spec.target.start == '1012-03-12'

    api_0_spec = [s for s in spec.api_specs if s.api_id == '0'][0]
    assert api_0_spec.col_specs[0].col_nms == ['col_1']
    assert api_0_spec.col_specs[0].type_ == 'float64'
    assert api_0_spec.col_specs[0].func == 'mean'
    assert api_0_spec.col_specs[0].format == {'col_1': '.1%'}
    assert api_0_spec.col_specs[0].rename == {'col_1': 'new name'}
    assert api_0_spec.row_specs[0].cond == 'col_2 == 1'
    assert api_0_spec.index.shift == "1D"
    assert api_0_spec.params == dict(key1="val1", key2="val2")

    api_0_spec = [s for s in spec.api_specs if s.api_id == '14'][0]
    assert api_0_spec.col_specs == []

    assert spec.row_joins == [["0", "14"]]


def test_spec_from_yaml_str_with_params():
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

    target:
        freq: ${FREQ:2Y}

    APIs:
      ${API_1}:
        cols:
          - names: [${COL:col 1}]
            type: ${TYPE}
            func: ${NO_VAL:mean}
      "14": *NO_CHANGE
    '''
    kwargs = {'API_1': '999', 'FREQ': '1D'}
    spec = Spec.from_yaml_str(yaml_str, **kwargs)

    assert spec.target.freq == '1D'

    api_0_spec = [s for s in spec.api_specs if s.api_id == '999'][0]
    assert api_0_spec.col_specs[0].col_nms == ['col 1']
    assert api_0_spec.col_specs[0].type_ is None
    assert api_0_spec.col_specs[0].func == 'mean'

    api_0_spec = [s for s in spec.api_specs if s.api_id == '14'][0]
    assert api_0_spec.col_specs == []


def test_open_non_existant_spec_file():
    """
    Test that we correctly handle a FileNotFoundError when opening a Spec file.
    """
    spec_file_nm = "hi i don't exist"
    with pytest.raises(FileNotFoundErrorWithMsg):
        assemble_spec(spec_file_nm=spec_file_nm)
