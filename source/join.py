"""
Methods for joining two datasets.
"""
import pandas as pd

from source.data_set import DataSet
from source.exceptions import DTypeMismatchError, STypeMismatchError, \
    JoinSpecificationException
from source.key_maker import get_common_pk_nm
from source.spec import APIs


SIMPLE = 'simple'
METHOD = 'method'


def join(spec: dict) -> DataSet:
    """
    Joins DataSets according to the yaml join specification.

    Parameters
    ----------
    spec
        A yaml string that describes the join to take place.

    Returns
    -------
    DataSet
        A new DataSet resulting from the join.
    """
    api1_id = spec[APIs][0]
    api2_id = spec[APIs][1]

    ds1 = DataSet.from_api_call(api1_id)
    ds2 = DataSet.from_api_call(api2_id)

    if spec[METHOD] == SIMPLE:
        return _simple_join(ds1, ds2)
    else:
        raise JoinSpecificationException(
            f"Unknown {METHOD}: {spec[METHOD]}"
        )


def _simple_join(ds1: DataSet,
                 ds2: DataSet) -> DataSet:
    """
    Joins two datasets of like dtype and stype.

    Parameters
    ----------
    ds1 : DataSet
        One of the DataSets to be joined.
    ds2 : DataSet
        The other DataSet to be joined.

    Returns
    -------
    DataSet
        A new DataSet resulting from the join.
    """
    _validate_simple_join(ds1, ds2)

    join_key = get_common_pk_nm(ds1.dtype, ds1.stype)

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


def _validate_simple_join(ds1: DataSet, ds2: DataSet):
    if ds1.dtype != ds2.dtype:
        raise DTypeMismatchError(f"Could not join the DataSets due to mismatch"
                                 f" in dtypes: {ds1.dtype} and {ds2.dtype}.")

    if ds1.stype != ds2.stype:
        raise STypeMismatchError(f"Could not join DataSets due to mismatch in"
                                 f" stypes: {ds1.stype} and {ds2.stype}.")
