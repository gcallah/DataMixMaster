"""
Provides map of conversion formats to methods transforming a DataSet into
that format.

Attributes
----------
JSON : str
    The JSON DataSet format.
CSV : str
    The CSV

CONVERTERS : dict
    Maps conversion formats to methods that convert a DataSet into that format.
    All methods take one argument only: the DataSet to be converted.
"""

from source.data_set import DataSet

JSON = 'json'
CSV = 'csv'


def _to_json(ds: DataSet):
    return ds.to_json()


def _to_csv(ds: DataSet):
    return ds.to_csv()


CONVERTERS = {
    JSON: _to_json,
    CSV: _to_csv
}
