# Copyright 2020 API MixMaster LLC. All rights reserved.
"""
Provides map of conversion formats to methods transforming a DataSet into
that format.
"""
import datasource.data_fmts as dfmt
import report.data_set as ds
import report.converters.html_conv as hconv
import report.converters.ptml_conv as pconv

JSON = dfmt.JSON
CSV = dfmt.CSV
HTML = dfmt.HTML
PTML = dfmt.PTML


def convert(dset: ds.DataSet, fmt: str, sort=False, **kwargs):
    if not dfmt.is_valid_fmt(fmt):
        raise ValueError(f'Bad format in convert: {fmt=}')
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
