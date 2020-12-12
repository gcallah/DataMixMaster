# Copyright © 2020 API MixMaster LLC. All rights reserved.
import pytest

from source.exceptions import FileNotFoundErrorWithMsg
from source.spec import Spec, assemble_spec


def test_spec_from_yaml_str():
    """
    Test that we can build a Spec from a yaml str.
    """
    yaml_str = '''
    consts:
      &NO_CHANGE null

    APIs:
      - "0":
          freq: 1Y
          col_specs:
            - cols: [col_1]
              type: float64
              func: mean
          row_specs:
            - cond: eq
              col: col_2
              val: 1
      - "14": *NO_CHANGE
    '''
    spec = Spec.from_yaml_str(yaml_str)

    api_0_spec = [s for s in spec.api_specs if s.api_id == '0'][0]
    assert api_0_spec.freq == '1Y'
    assert api_0_spec.col_specs[0].col_nms == ['col_1']
    assert api_0_spec.col_specs[0].type_ == 'float64'
    assert api_0_spec.col_specs[0].func == 'mean'

    assert api_0_spec.row_specs[0].cond == 'eq'
    assert api_0_spec.row_specs[0].col == 'col_2'
    assert api_0_spec.row_specs[0].val == 1

    api_0_spec = [s for s in spec.api_specs if s.api_id == '14'][0]
    assert api_0_spec.freq is None
    assert api_0_spec.col_specs == []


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

    APIs:
      - ${API_1}:
          freq: ${FREQ:2Y}
          col_specs:
            - cols: [value]
              type: ${TYPE}
              func: ${NO_VAL:mean}
      - "14": *NO_CHANGE
    '''
    kwargs = {'API_1': '999', 'FREQ': '1D'}
    spec = Spec.from_yaml_str(yaml_str, **kwargs)

    api_0_spec = [s for s in spec.api_specs if s.api_id == '999'][0]
    assert api_0_spec.freq == '1D'
    assert api_0_spec.col_specs[0].col_nms == ['value']
    assert api_0_spec.col_specs[0].type_ is None
    assert api_0_spec.col_specs[0].func == 'mean'

    api_0_spec = [s for s in spec.api_specs if s.api_id == '14'][0]
    assert api_0_spec.freq is None
    assert api_0_spec.col_specs == []


def test_open_non_existant_spec_file():
    """
    Test that we correctly handle a FileNotFoundError when opening a Spec file.
    """
    spec_file_nm = "hi i don't exist"
    with pytest.raises(FileNotFoundErrorWithMsg):
        assemble_spec(spec_file_nm=spec_file_nm)
