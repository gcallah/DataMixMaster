"""
For converting DataSets into ptml files.
"""

import converters.html_conv as hc
import source.data_set as ds


def dset_to_ptml(dset: ds.DataSet, **kwargs) -> str:
    fnotes = hc.build_fnotes(dset, hc.HTMLTableFootnotes())
    table = hc.build_table(dset, fnotes)
    table_w_hdr = hc.build_table_w_hdr(
        dset.name, table, kwargs.get('download_btn', '')
    )
    return table_w_hdr
