
import os
import yaml

from source.exceptions import JoinRequestException

APIs = 'APIs'

# This should be in env var, but we set a default just in case:
JOIN_SPECS_DIR = os.getenv("JOIN_SPECS_DIR", default="../join_specs")


def assemble_spec_from_req(api1_id: str = None,
                           api2_id: str = None,
                           spec_str: str = None,
                           spec_file_nm: str = None) -> dict:
    """
    Assembles a join specification.

    Parameters
    ----------
    api1_id
        One of the APIs to be joined. (If given, api2_id must also be given.)
    api2_id
        The other API to be joined. (If given, api1_id must also be given.)
    spec_str
        A yaml-format string with the join specification.
    spec_file_nm
        The name of a file with the desired join specification.

    Returns
    -------
    dict
        The join specification.
    """

    if spec_file_nm:
        spec = _get_spec_from_file(spec_file_nm)
    elif spec_str:
        spec = _load_yaml_string(spec_str)
    else:
        raise JoinRequestException("No join spec given.")

    # if we are going to add apis to the join spec, we require both to be
    # present
    if api1_id and api2_id:
        _add_apis_to_spec(spec, api1_id, api2_id)
    elif (api1_id and not api2_id) or (not api1_id and api2_id):
        raise JoinRequestException(
            "Must provide either two api ids "
            "or both api ids need to be present "
            "in the join specification yaml.")

    return spec


def _get_spec_from_file(file_nm: str) -> dict:
    """
    Get a join specification from a file.
    """
    file_path = f'{JOIN_SPECS_DIR}/{file_nm}'
    file = open(file_path, "r")

    yaml_str = file.read()
    return _load_yaml_string(yaml_str)


def _add_apis_to_spec(
        spec: dict,
        api1_id: str,
        api2_id: str) -> dict:
    """
    Set the join specification to use certain APIs.
    """
    spec[APIs] = [api1_id, api2_id]
    return spec


def _load_yaml_string(yaml_str: str):
    """
    Safely load a yaml string.
    """
    # per pyyaml's warning, we load yaml using the SafeLoader:
    # https://github.com/yaml/pyyaml/wiki/PyYAML-yaml.load(input)-Deprecation
    return yaml.safe_load(yaml_str)
