# Copyright © 2020 API MixMaster LLC. All rights reserved.

from source.data_set import DataSet
from source.spec import APISpec


def transform(ds: DataSet, api_spec: APISpec) -> DataSet:
    """
    Transform a DataSet according to the api spec.

    Parameters
    ----------
    ds: DataSet
    api_spec : APISpec

    Returns
    -------
    DataSet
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
