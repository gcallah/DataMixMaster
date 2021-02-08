# Copyright © 2020 API MixMaster LLC. All rights reserved.

from source.data_set import DataSet
from source.join_cols import join_cols
from source.join_rows import perform_row_joins
from source.post_process import post_process
from aql.spec import Spec
from source.transform import transform


def fetch(spec: Spec) -> DataSet:
    """
    Fetch a DataSet based on the specification.

    Parameters
    ----------
    spec : Spec
        A specification

    Returns
    -------
    DataSet
    """
    dss = []
    for api_spec in spec.api_specs:
        ds = DataSet.from_api_call(api_spec.api_id)
        ds = transform(ds, api_spec, spec.target)
        dss.append(ds)

    dss = perform_row_joins(dss, spec)
    ds = join_cols(dss)

    ds = post_process(ds, spec)

    return ds
