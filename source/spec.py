
import os
import yaml
import re

from source.exceptions import FetchDataRequestException

APIs = 'APIs'

# This should be in env var, but we set a default just in case:
JOIN_SPECS_DIR = os.getenv("JOIN_SPECS_DIR", default="../join_specs")


class Spec:
    """
    The specification for the creation of a new DataSet based on other
    datasets.

    Each api_spec contains instructions for how an API response's DataSet
    will be transformed. If there is more than one api_spec, the results
    of all the DataSet transformations will be joined into a new DataSet.
    """
    def __init__(self, api_specs):
        self.api_specs = [APISpec.from_dict(api_spec)
                          for api_spec in api_specs]

    def __str__(self):
        ret_str = ""
        for api_spec in self.api_specs:
            ret_str += str(api_spec) + " "
        return ret_str

    @classmethod
    def from_yaml_str(cls, yaml_str):
        """
        Creates a join spec from a yaml string.
        """
        yaml_spec = _load_yaml_string(yaml_str)
        api_specs = yaml_spec[APIs]
        return cls(api_specs)

    @classmethod
    def from_api_ids(cls, api_ids):
        """
        Creates a join spec of two APIs that need no modification to be
        joined.
        """
        api_specs = [{api_id: None} for api_id in api_ids]
        return cls(api_specs)


class APISpec:
    """
    Specification for how an API needs to be transformed in order to be joined.

    Attributes
    ----------
    api_id : str
        The id of the API to be transformed.
    freq : str
        (for Time Series only) The frequency the DataSet is being transformed
        into.
    by_col : list
        Transformation instructions for each column in the DataSet.
    """

    def __init__(self, api_id, freq, col_specs):
        self.api_id = api_id
        self.freq = freq
        self.by_col = [ColSpec.from_dict(col_spec)
                       for col_spec in col_specs] if col_specs else None

    def __str__(self):
        return self.api_id  # + self.freq

    @classmethod
    def from_dict(cls, d):
        # the api id should be the only key in this dictionary
        api_id = next(iter(d))
        api_spec = d[api_id]
        freq = api_spec.get('freq') if api_spec else None
        col_specs = api_spec.get('col_specs') if api_spec else None
        return cls(
            api_id=str(api_id),
            freq=freq,
            col_specs=col_specs)


class ColSpec:
    """
    Details how columns will be resampled for the Join.

    Attributes
    ----------
    col_nms : list
        The names of the columns affected by the specified tranformation
    type_ : str
        The datatype we cast the column into *before* the transformation is
        applied.
    func : str
        The name of the function transforming the columns.
    """

    def __init__(self, col_nms, func, type_):
        self.col_nms = col_nms
        self.type_ = type_
        self.func = func

    @classmethod
    def from_dict(cls, d):
        return cls(d["cols"], d["func"], d["type"])


def assemble_spec(api1_id: str = None,
                  api2_id: str = None,
                  spec_str: str = None,
                  spec_file_nm: str = None) -> Spec:
    """
    Assembles and returns a join specification dict.

    Parameters
    ----------
    api1_id
        One of the APIs to be joined.
        (If given, api2_id must also be given.)
    api2_id
        The other API to be joined.
        (If given, api1_id must also be given.)
    spec_str
        A yaml-format string with the join specification.
    spec_file_nm
        The name of a file with the desired join specification.

    Returns
    -------
    Spec
        The join specification.
    """
    if spec_file_nm:
        spec_str = _get_spec_from_file(spec_file_nm)

    if not spec_str:
        api_ids = []
        if api1_id:
            api_ids.append(api1_id)
        if api2_id:
            api_ids.append(api2_id)

        if not api_ids:
            raise FetchDataRequestException(
                "Not enough data to build Spec. Please provide either an "
                "api_id, spec_file_name, or a spec string in the request."
            )

        spec = Spec.from_api_ids(api_ids)

    else:
        spec = Spec.from_yaml_str(spec_str)
        _add_apis_to_spec(spec, api1_id, api2_id)

    return spec


def _get_spec_from_file(file_nm: str) -> str:
    """
    Get a join specification from a file.
    """
    file_path = f'{JOIN_SPECS_DIR}/{file_nm}'
    file = open(file_path, "r")

    yaml_str = file.read()
    return yaml_str


def _add_apis_to_spec(
        spec: Spec,
        api1_id: str,
        api2_id: str):
    """
    Set the join specification to use certain APIs.
    """
    if api1_id:
        spec.api_specs[0].api_id = api1_id

    if api2_id:
        spec.api_specs[1].api_id = api2_id


def _load_yaml_string(yaml_str: str):
    """
    Safely load a yaml string.
    """
    yaml_str = _load_env_vars(yaml_str)

    # per pyyaml's warning, we load using safe_load:
    # https://github.com/yaml/pyyaml/wiki/PyYAML-yaml.load(input)-Deprecation
    return yaml.safe_load(yaml_str)


def _load_env_vars(yaml_str):
    """
    Load env vars into yaml string.

    Expressions of the form ${ENV_VAR} are replaced by the environment variable
    ENV_VAR or None if ENV_VAR is not set.

    Expressions of the form ${ENV_VAR:<default>} are replaced by the
    environment variable ENV_VAR or <default> if ENV_VAR is not set.
    """
    pattern = re.compile(r'.*?\${(\w+)}.*?')
    matches = pattern.findall(yaml_str)
    for m in matches:
        yaml_str = yaml_str.replace(
            f'${{{m}}}', os.getenv(m, 'null')
        )

    pattern = re.compile(r'''.*?\${(\w+):(['"]?\w+['"]?)}.*?''')
    matches = pattern.findall(yaml_str)
    for m in matches:
        key = m[0]
        default = m[1]
        yaml_str = yaml_str.replace(
            f'${{{key}:{default}}}', os.getenv(key, default)
        )

    return yaml_str
