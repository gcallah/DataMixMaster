# Copyright © 2020 API MixMaster LLC. All rights reserved.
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
from source.converters.hmtl_conv import HTMLFormatter

JSON = 'json'
CSV = 'csv'
HTML = 'html'


def convert(ds: DataSet, fmt: str, **kwargs):
    return _CONVERTERS[fmt](ds, **kwargs)


def _to_json(ds: DataSet, **kwargs):
    return ds.to_json()


def _to_csv(ds: DataSet, **kwargs):
    return ds.to_csv()


def _to_html(ds: DataSet, page: bool = True, **kwargs):
    return HTMLFormatter(ds, page).format()


_CONVERTERS = {
    JSON: _to_json,
    CSV: _to_csv,
    HTML: _to_html
}
