"""
Methods for joining two datasets.
"""
import pandas as pd

from source.data_set import DataSet
from source.exceptions import DTypeMismatchError, STypeMismatchError
from source.key_maker import get_common_pk_nm
from source.spec import JoinSpec, APISpec

SIMPLE = 'simple'
METHOD = 'method'


def join(spec: JoinSpec) -> DataSet:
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
    api1_id = spec.api_specs[0].api_id
    api2_id = spec.api_specs[1].api_id

    ds1 = DataSet.from_api_call(api1_id)
    ds2 = DataSet.from_api_call(api2_id)

    ds1 = _normalize_data_set(ds1, spec.api_specs[0])
    ds2 = _normalize_data_set(ds2, spec.api_specs[0])

    return _normalized_join(ds1, ds2)


def _normalize_data_set(ds: DataSet,
                        api_spec: APISpec) -> DataSet:
    """
    Prepare DataSet for join according to the api spec.

    Parameters
    ----------
    ds: DataSet
    api_spec : APISpec

    Returns
    -------

    """
    # no changes specified; therefore return DataSet as-is
    if not api_spec.freq and not api_spec.by_col:
        return ds

    type_casters = dict()
    ds.data = ds.data.astype({})
    for col_spec in api_spec.by_col:
        type_ = col_spec.type_
        col_nms = col_spec.col_nms
        type_casters.update({col_nm: type_ for col_nm in col_nms})

    ds.data = ds.data.astype(type_casters)

    converters = dict()
    for col_spec in api_spec.by_col:
        func = col_spec.func
        col_nms = col_spec.col_nms
        converters.update({col_nm: func for col_nm in col_nms})

    ds.data = ds.data.resample(api_spec.freq).agg(converters)

    ds.stype = api_spec.freq
    return ds


def _normalized_join(ds1: DataSet,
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
