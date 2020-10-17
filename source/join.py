"""
Methods for joining two datasets.
"""
import yaml
import pandas as pd

from source.api import get_api
from source.data_set import DataSet, DTYPE, STYPE
from source.exceptions import DTypeMismatchError, STypeMismatchError, \
    JoinSpecificationException
from source.key_maker import get_common_pk_nm


APIS = 'APIs'
SIMPLE = 'SIMPLE'
JOIN_KEY = 'join_key'
JOIN_METHOD = 'join_method'


def simple_join_spec(api1_id: int, api2_id: int) -> str:
    """
    Returns a YAML string specifying how the simple join is to happen.

    Parameters
    ----------
    api1_id
        The id of an API to be joined.
    api2_id
        The id of another API to be joined.

    Returns
    -------
    str
        A string which contains the YAML-encoded join specification.
    """
    api1 = get_api(api1_id)

    pk = get_common_pk_nm(api1[DTYPE], api1[STYPE])

    join_spec = {
        APIS: [api1_id, api2_id],
        JOIN_KEY: pk,
        JOIN_METHOD: SIMPLE
    }

    return yaml.dump(join_spec)


def join(yaml_spec: str) -> DataSet:
    """
    Joins DataSets according to the yaml join specification.

    Parameters
    ----------
    yaml_spec
        A yaml string that describes the join to take place.

    Returns
    -------
    DataSet
        A new DataSet resulting from the join.
    """
    join_spec = yaml.load(yaml_spec)

    api1_id = join_spec[APIS][0]
    api2_id = join_spec[APIS][1]

    ds1 = DataSet.from_api_call(api1_id)
    ds2 = DataSet.from_api_call(api2_id)

    if join_spec[JOIN_METHOD] == SIMPLE:
        return _simple_join(ds1, ds2, join_key=join_spec[JOIN_KEY])
    else:
        raise JoinSpecificationException(
            f"Unknown {JOIN_METHOD}: {join_spec[JOIN_METHOD]}"
        )


def _simple_join(ds1: DataSet,
                 ds2: DataSet,
                 join_key: str) -> DataSet:
    """
    Joins two datasets of like dtype and stype.

    Parameters
    ----------
    ds1 : DataSet
        One of the DataSets to be joined.
    ds2 : DataSet
        The other DataSet to be joined.
    join_key : str

    Returns
    -------
    DataSet
        A new DataSet resulting from the join.
    """
    _validate_simple_join(ds1, ds2)

    merged_df = pd.merge(
        left=ds1.data,
        right=ds2.data,
        how='outer',
        on=join_key)

    ds = DataSet.from_join(name=ds1.name + " + " + ds2.name,
                           descr=ds1.descr + " + " + ds2.descr,
                           dtype=ds1.dtype,
                           stype=ds1.stype,
                           df=merged_df)

    return ds


def _validate_simple_join(ds1, ds2):
    if ds1.dtype != ds2.dtype:
        raise DTypeMismatchError(f"Could not join the DataSets due to mismatch"
                                 f" in dtypes: {ds1.dtype} and {ds2.dtype}.")

    if ds1.stype != ds2.stype:
        raise STypeMismatchError(f"Could not join DataSets due to mismatch in"
                                 f" stypes: {ds1.stype} and {ds2.stype}.")
