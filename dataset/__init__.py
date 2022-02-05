"""
Export interface for clients of the dataset package.

* Note: We are working on exporting all our interface functions
  and classes from this file. This is work is not yet finished.
"""

import typing as t
import dataset.data_set as ds


def from_api_call(api_id: t.Union[str, int]):
    """
    Call an API and return a DataSet from the response.

    Parameters
    ----------
    api_id
        The id of the api to be called.

    Returns
    -------
    DataSet
        Constructed from the API's configuration and API call's response.
    """
    dset = ds.from_api_call(api_id)
    if not dset:
        raise UnfetchableDataSet("Could not fetch dataset.")
    return dset


class UnfetchableDataSet(Exception):
    pass
