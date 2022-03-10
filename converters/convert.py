# Copyright 2020 API MixMaster LLC. All rights reserved.
"""
Provides map of conversion formats to methods transforming a DataSet into
that format.
"""
import dataset.data_set as ds
import converters.html_conv as hconv
import converters.ptml_conv as pconv

JSON = 'json'
CSV = 'csv'
HTML = 'html'
PTML = 'ptml'


def convert(dset: ds.DataSet, fmt: str, sort=False, **kwargs):
    return _CONVERTERS[fmt](dset, sort=sort, **kwargs)


def to_json(dset: ds.DataSet, sort=False, **kwargs):
    return dset.to_json(sort)


def to_csv(dset: ds.DataSet, **kwargs):
    return dset.to_csv()


def to_html(dset: ds.DataSet, **kwargs):
    return hconv.dset_to_html(dset, **kwargs)


def to_ptml(dset: ds.DataSet, **kwargs):
    return pconv.dset_to_ptml(dset, **kwargs)


_CONVERTERS = {
    JSON: to_json,
    CSV: to_csv,
    HTML: to_html,
    PTML: to_ptml
}
