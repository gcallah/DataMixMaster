"""
For converting DataSets into ptml files.
"""
import typing as t

import report.converters.html_conv as hconv
import report.data_set as ds

import common.html_out as ho

INCLS = 'incls'
HEAD_INCLS = 'head_incls'
PRE_TBL_INCLS = 'pre_tbl_incls'
OUTER_BODY_CLASS = 'wrapper'
INNER_BODY_CLASS = 'content'


def dset_to_ptml(dset: ds.DataSet, **kwargs) -> str:
    fnotes = hconv.build_fnotes(dset, hconv.HTMLTableFootnotes())
    table = hconv.build_table(dset, fnotes)
    table_w_hdr = hconv.build_table_w_hdr(
        dset.name, table, kwargs.get(hconv.DOWNLOAD_BTN, '')
    )
    return _build_full_page(
        kwargs.get(INCLS, {}).get(HEAD_INCLS, []),
        kwargs.get(INCLS, {}).get(PRE_TBL_INCLS, []),
        fnotes,
        table_w_hdr
    )


def _build_full_page(
        head_incls: list,
        pre_table_incls: list,
        fnotes: hconv.HTMLTableFootnotes,
        table_w_hdr: str) -> str:
    return ho.html_doc(
        ho.metadata(_build_includes(head_incls))
        + ho.body(
            ho.div(
                _build_includes(pre_table_incls)
                + ho.div(
                    table_w_hdr
                    + hconv.build_fnote_text(fnotes),
                    INNER_BODY_CLASS
                ),
                OUTER_BODY_CLASS
            )
        )
    )


def _build_includes(file_nms: t.List[str]):
    return "\n" + "\n".join([_build_include(nm) for nm in file_nms]) + "\n"


def _build_include(file_nm: str):
    return f"<!--include {file_nm} -->"
