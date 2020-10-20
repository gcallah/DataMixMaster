
import os
import yaml

APIs = 'APIs'

# This should be in env var, but we set a default just in case:
JOIN_SPECS_DIR = os.getenv("JOIN_SPECS_DIR", default="../join_specs")


def get_spec_from_file(file_nm: str) -> dict:
    """
    Get a join specification from a file.

    Parameters
    ----------
    file_nm
        The name of the yaml spec file.

    Returns
    -------
    dict
        A dictionary representation of the yaml spec.
    """
    file_path = f'{JOIN_SPECS_DIR}/{file_nm}'
    file = open(file_path, "r")

    # per pyyaml's warning, we load yaml using the SafeLoader:
    # https://github.com/yaml/pyyaml/wiki/PyYAML-yaml.load(input)-Deprecation
    return yaml.safe_load(file.read())


def add_apis_to_spec(
        spec: dict,
        api1_id: str,
        api2_id: str) -> dict:
    """
    Adds APIs to a join specification without APIs already present

    Parameters
    ----------
    spec : dict
    api1_id : str
    api2_id : str

    Returns
    -------

    """
    spec[APIs] = [api1_id, api2_id]
    return spec
