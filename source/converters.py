"""
Defines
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
