# Copyright © 2020 API MixMaster LLC. All rights reserved.

import os
from unittest import mock

from source.spec import Spec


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
            - cols: [value]
              type: float64
              func: mean
      - "14": *NO_CHANGE
    '''
    spec = Spec.from_yaml_str(yaml_str)

    api_0_spec = [s for s in spec.api_specs if s.api_id == '0'][0]
    assert api_0_spec.freq == '1Y'
    assert api_0_spec.by_col[0].col_nms == ['value']
    assert api_0_spec.by_col[0].type_ == 'float64'
    assert api_0_spec.by_col[0].func == 'mean'

    api_0_spec = [s for s in spec.api_specs if s.api_id == '14'][0]
    assert api_0_spec.freq is None
    assert api_0_spec.by_col is None


@mock.patch.dict(os.environ, {'API_1': '999', 'FREQ': '1D'})
def test_spec_from_yaml_str_with_params():
    """
    Test that we can load a yaml str whe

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
    spec = Spec.from_yaml_str(yaml_str)

    api_0_spec = [s for s in spec.api_specs if s.api_id == '999'][0]
    assert api_0_spec.freq == '1D'
    assert api_0_spec.by_col[0].col_nms == ['value']
    assert api_0_spec.by_col[0].type_ is None
    assert api_0_spec.by_col[0].func == 'mean'

    api_0_spec = [s for s in spec.api_specs if s.api_id == '14'][0]
    assert api_0_spec.freq is None
    assert api_0_spec.by_col is None
