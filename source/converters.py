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
HTML = 'html'


def convert(ds: DataSet, fmt: str):
    return _CONVERTERS[fmt](ds)


def _to_json(ds: DataSet):
    return ds.to_json()


def _to_csv(ds: DataSet):
    return ds.to_csv()


def _to_html(ds: DataSet):
    html = f'<h1>{ds.name}</h1>\n'
    html += ds.data.to_html()
    return html


_CONVERTERS = {
    JSON: _to_json,
    CSV: _to_csv,
    HTML: _to_html
}
