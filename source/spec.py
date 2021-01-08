# Copyright © 2020 API MixMaster LLC. All rights reserved.

import os
from pathlib import Path
from typing import List

import yaml
import re

from source.exceptions import FetchDataRequestException, \
    FileNotFoundErrorWithMsg

TARGET = 'target'
FREQ = 'freq'
APIs = 'APIs'
ORIGIN = 'origin'
START = 'start'
COL_FORMATS = 'col_formats'
COL_RENAMES = 'col_renames'
TITLE = 'title'
ROW_JOINS = 'row_joins'

# This should be in env var, but we set a default just in case:
AQL_DIR = os.getenv("AQL_DIR", default="../aql_queries")


class Spec:
    """
    The specification for the creation of a new DataSet based on other
    datasets.

    Each api_spec contains instructions for how an API response's DataSet
    will be transformed. If there is more than one api_spec, the results
    of all the DataSet transformations will be joined into a new DataSet.
    """
    def __init__(self,
                 apis: dict,
                 target: dict = None,
                 title: str = None,
                 row_joins: List[List[str]] = None):
        self.api_specs = [APISpec.from_dict(str(api_id), api_spec)
                          for api_id, api_spec in apis.items()]
        self.target = Target.from_dict(target)
        self.title = title
        self.row_joins = row_joins or []

    def __str__(self):
        api_specs = '\n'.join([str(api_spec)
                               for api_spec in self.api_specs])

        return "\n".join([f'target: ({self.target})',
                          f'APIs: {api_specs}',
                          f'title: {self.title}'])

    @classmethod
    def from_yaml_str(cls, yaml_str, **kwargs):
        """
        Creates a join spec from a yaml string.
        """
        yaml_spec = _load_yaml_string(yaml_str, **kwargs)

        return cls(
            apis=yaml_spec[APIs],
            target=yaml_spec.get(TARGET, dict()),
            title=yaml_spec.get(TITLE),
            row_joins=yaml_spec.get(ROW_JOINS)
        )

    @classmethod
    def from_api_ids(cls, api_ids):
        """
        Creates a join spec of two APIs that need no modification to be
        joined.
        """
        apis = {api_id: None for api_id in api_ids}
        return cls(
            apis=apis,
            target=dict()
        )


class Target:
    """
    Specifies target conditions for the resulting DataSet.

    Attributes
    ----------
    freq : str
        The frequency the API datasets should conform to.
    origin : str
        A point a time series should go through.
    start : str
        The lower bound of the time series. All times in the resulting DataSet
        strictly less than it are discarded.
    """
    def __init__(self,
                 freq: str = None,
                 origin: str = None,
                 start: str = None):
        self.freq = freq
        self.origin = origin
        self.start = start

    def __str__(self):
        return "\n".join([f'freq: {self.freq}',
                          f'origin: {self.origin}',
                          f'start: {self.start}'])

    @classmethod
    def from_dict(cls, d):
        return cls(
            d.get(FREQ),
            d.get(ORIGIN),
            d.get(START)
        )


class APISpec:
    """
    Specification for how an API needs to be transformed in order to be joined.

    Attributes
    ----------
    api_id : str
        The id of the API to be transformed.
    col_specs : list
        Transformation instructions for each column in the DataSet.
    row_specs : list
        Transformation instructions for the DataSet's rows.
    index : list
        Transformation instructions for the DataSet's index.
    params : dict
        Overwrites variable url parameters in API call.
    """

    def __init__(self, api_id, cols, rows, index, params):
        self.api_id = api_id
        self.col_specs = [ColSpec.from_dict(c) for c in cols] if cols else []
        self.row_specs = [RowSpec.from_dict(r) for r in rows] if rows else []
        self.index = IndexSpec.from_dict(index) if index else None
        self.params = params

    def __str__(self):
        ret = f"{self.api_id}: "
        if self.col_specs:
            ret += f" col_specs=({([str(c) for c in self.col_specs])})"
        if self.row_specs:
            ret += f" row_specs=({([str(r) for r in self.row_specs])})"
        if self.index:
            ret += f" index=({str(self.index)})"
        if self.params:
            ret += f" params=({str(self.params)})"

        return ret

    @classmethod
    def from_dict(cls, api_id: str, d: dict):
        """
        Builds a AQL Spec from a dictionary.

        Parameters
        ----------
        api_id : str
        d : dict

        Returns
        -------
        APISpec
        """
        return cls(
            api_id=api_id,
            cols=d.get('cols') if d else None,
            rows=d.get('rows') if d else None,
            index=d.get('index') if d else None,
            params=d.get('params') if d else None
        )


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
    closed : str
        Determines which end of a resampling interval will be closed.
    label : str
        Determines which end of a resampling interval will serve as the index
        label.
    format : dict
        A map of column names to their column's desired formatting.
    rename : dict
        A map of column names to their desired names.
    """

    def __init__(self, col_nms, func=None, type_=None, closed=None,
                 label=None, format_=None, rename=None):
        self.col_nms = col_nms
        self.type_ = type_
        self.func = func
        self.closed = closed
        self.label = label
        self.format = format_ or dict()
        self.rename = rename or dict()

    def __str__(self):
        return f"col_nms=({str(self.col_nms)})" \
               f" type_=({self.type_ if self.type_ else 'None'})" \
               f" func=({self.func if self.func else 'None'})" \
               f" closed=({self.closed})" \
               f" label=({self.label})" \
               f" format=({self.format})" \
               f" rename=({self.rename})"

    @classmethod
    def from_dict(cls, d: dict):
        """
        Builds a AQL ColSpec from a dictionary.

        Parameters
        ----------
        d : dict

        Returns
        -------
        ColSpec
        """
        return cls(d["names"],
                   d.get("func"),
                   d.get("type"),
                   d.get("closed"),
                   d.get("label"),
                   d.get("format"),
                   d.get("rename"))


class RowSpec:
    """
    Details which rows will be selected in the DataSet.

    Attributes
    ----------
    cond: str
        The filter condition (e.g. "eq")

    """

    def __init__(self, cond):
        self.cond = cond

    def __str__(self):
        return f"cond=({self.cond})"

    @classmethod
    def from_dict(cls, d):
        return cls(d["cond"])


class IndexSpec:

    def __init__(self, shift):
        self.shift = shift

    def __str__(self):
        return f"shift=({self.shift})"

    @classmethod
    def from_dict(cls, d):
        """
        Builds a AQL IndexSpec from a dictionary.

        Parameters
        ----------
        d : dict

        Returns
        -------
        IndexSpec
        """
        return cls(d["shift"])


def assemble_spec(api_ids: List[str] = None,
                  spec_str: str = None,
                  spec_file_nm: str = None,
                  **kwargs) -> Spec:
    """
    Assembles and returns a Spec.

    Parameters
    ----------
    api_ids : List[str]
        A list of API ids.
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
        if not api_ids:
            raise FetchDataRequestException(
                "Not enough data to build Spec. Please provide either an "
                "api_id, spec_file_name, or a spec string in the request."
            )

        spec = Spec.from_api_ids(api_ids)

    else:
        spec = Spec.from_yaml_str(spec_str, **kwargs)
        _add_apis_to_spec(spec, api_ids)

    return spec


def _get_spec_from_file(file_nm: str) -> str:
    """
    Get a join specification from a file.
    """
    file_dir = Path(AQL_DIR)
    file = file_dir / file_nm
    try:
        yaml_str = file.read_text()
    except FileNotFoundError:
        raise FileNotFoundErrorWithMsg(
            f"Could not find an AQL file with the following name: {file_nm}"
        )

    return yaml_str


def _add_apis_to_spec(
        spec: Spec,
        api_ids: List[str]):
    """
    Set the join specification to use the provided APIs.
    """
    if not api_ids:
        return

    for i, api_id in enumerate(api_ids):
        try:
            spec.api_specs[i].api_id = api_id
        except IndexError:
            break


def _load_yaml_string(yaml_str: str, **kwargs):
    """
    Safely load a yaml string.
    """
    yaml_str = _load_env_vars(yaml_str, **kwargs)

    # per pyyaml's warning, we load using safe_load:
    # https://github.com/yaml/pyyaml/wiki/PyYAML-yaml.load(input)-Deprecation
    return yaml.safe_load(yaml_str)


def _load_env_vars(yaml_str, **kwargs):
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
            f'${{{m}}}', kwargs.get(m, 'null')
        )

    pattern = re.compile(r'''.*?\${(\w+):(['"]?(\w|\s)+['"]?)}.*?''')
    matches = pattern.findall(yaml_str)
    for m in matches:
        key = m[0]
        default = m[1]
        yaml_str = yaml_str.replace(
            f'${{{key}:{default}}}', kwargs.get(key, default)
        )

    return yaml_str
