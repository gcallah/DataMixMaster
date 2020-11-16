# Copyright © 2020 API MixMaster LLC. All rights reserved.

from source.data_set import DataSet
from source.join import join
from source.post_process import post_process
from source.spec import Spec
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
        ds = transform(ds, api_spec, spec.origin, spec.start)
        dss.append(ds)

    ds = join(dss)

    ds = post_process(ds, spec.col_renames, spec.title)

    return ds
