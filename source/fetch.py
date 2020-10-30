# Copyright © 2020 API MixMaster LLC. All rights reserved.
from source.data_set import DataSet
from source.join import join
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
    dss = [transform(DataSet.from_api_call(api_spec.api_id), api_spec)
           for api_spec in spec.api_specs]

    ds = join(dss)

    return ds
