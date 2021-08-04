# Copyright 2020 API MixMaster LLC. All rights reserved.
"""
Provides map of conversion formats to methods transforming a DataSet into
that format.
"""
import source.data_set as ds
import converters.html_conv as hconv

JSON = 'json'
CSV = 'csv'
HTML = 'html'


def convert(dset: ds.DataSet, fmt: str, **kwargs):
    return _CONVERTERS[fmt](dset, **kwargs)


def _to_json(dset: ds.DataSet, **kwargs):
    return dset.to_json()


def _to_csv(dset: ds.DataSet, **kwargs):
    return dset.to_csv()


def _to_html(dset: ds.DataSet, **kwargs):
    return hconv.HTMLFormatter(dset, **kwargs).format()


_CONVERTERS = {
    JSON: _to_json,
    CSV: _to_csv,
    HTML: _to_html
}
