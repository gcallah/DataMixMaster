
"""
rpt.py:

    This module manages creating a report
    from various data sources.
    It will accept any number of data sources as input,
    load the data into them, then construct a resulting data
    set from the data sources and various instructions on
    how to combine them.
    It contains a functional interface to the converters for
    backwards compatibility.
"""
import datasource.data_fmts as dfmt
import converters.convert as cvrt
import report.data_set as ds

# Our output formats:
JSON = dfmt.JSON
CSV = dfmt.CSV
HTML = dfmt.HTML
PTML = dfmt.PTML


def convert(dset: ds.DataSet, fmt: str, sort=False, **kwargs):
    return cvrt.convert(dset, fmt, sort=sort, **kwargs)


class Report():
    def __init__(self, name, src_ids=[]):
        self.name = name
        for src_id in src_ids:
            if not isinstance(src_id, str):
                raise ValueError('Source IDs must be strings; '
                                 + f'{type(src_id)=}')
        self.src_ids = src_ids

    def __len__(self):
        return len(self.src_ids)

    def get_name(self):
        return self.name

    def add_src_id(self, src_id):
        self.src_ids.append(src_id)
