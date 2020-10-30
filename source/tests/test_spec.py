
from source.spec import Spec


def test_spec_from_yaml_str():
    """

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

    api_0_spec = [s for s in spec.api_specs if s.api_id == "0"][0]
    assert api_0_spec.freq == "1Y"
    assert api_0_spec.by_col[0].col_nms == ['value']
    assert api_0_spec.by_col[0].type_ == 'float64'
    assert api_0_spec.by_col[0].func == 'mean'

    api_0_spec = [s for s in spec.api_specs if s.api_id == "14"][0]
    assert api_0_spec.freq is None
    assert api_0_spec.by_col is None
