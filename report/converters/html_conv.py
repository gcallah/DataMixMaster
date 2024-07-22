# Copyright 2020 API MixMaster LLC. All rights reserved.

import html
import os

from pathlib import Path
from typing import List

from common.html_out import (
    par, td, th, tr, link, thead, table, tbody, body, html_doc, page_head,
    metadata, style
)

import backendcore.common.time_fmts as tfmt
import report.data_set as ds

CSS_DIR = os.getenv("CSS_DIR", default="static/css")
FULL_PAGE = 'page'
DOWNLOAD_BTN = 'download_btn'
HEAD = 'head'
LOGO_MENU = 'logo_menu'
CSS_PATH = 'css_path'


def fmt_date_index(stype, index):
    date_format = tfmt.get_date_fmt(stype)
    return index.strftime(date_format)


def build_thead(dset: ds.DataSet, fnotes=None):
    """
    Builds HTML table head.
    Include footnotes if present.
    """
    txt = th('')  # 1 empty TH to start!
    for col in dset.cols:
        col_head = html.escape(col.name)
        if fnotes is not None:
            fnote = fnotes.get_by_col_nm(col.name)
            if fnote:
                fnote_link = link(text=f'[{fnote.num}]',
                                  dest=f'#section{fnote.num}')
                col_head += ' ' + fnote_link
        txt += th(col_head)
    return thead(tr(txt))


def build_tbody(dset: ds.DataSet):
    """
    Builds HTML table body.
    """
    txt = ""
    for index, row in dset.iterrows():
        if dset.is_time_series():
            index = fmt_date_index(dset.get_freq(), index)
        index = html.escape(str(index))
        trow = th(index)
        for entry in row:
            entry = html.escape(prep_table_entry(entry))
            trow += td(entry)
        txt += tr(trow)
    return tbody(txt)


def prep_table_entry(entry) -> str:
    if ds.entry_is_null(entry):
        return "NaN"
    return str(entry)


def build_table(dset: ds.DataSet, fnotes=None) -> str:
    """
    Builds an HTML table.
    """
    return table(build_thead(dset, fnotes) + build_tbody(dset))


def get_fnote_text(col):
    fnotes = []
    for k, v in col.footnotes.items():
        fnotes.append(f'{k.title()}: {v}')
    text = '<br>'.join(fnotes)
    return text


def build_fnote_text(fnotes):
    fnote_text = ""
    for fnote in fnotes:
        fnote_text += par(f'[{fnote.num}] ' + fnote.text,
                          attrs=dict(id=f'section{fnote.num}'))
    return fnote_text


def build_fnotes(dset: ds.DataSet, fnotes):
    for col in dset.cols:
        text = get_fnote_text(col)
        fnotes.update(col, text)
    return fnotes


def create_style(css_path=None):
    """
    Generate the page's style tag.
    """
    if css_path:
        return link('',
                    dest=css_path,
                    attrs=dict(rel='stylesheet',
                               type='text/css'))
    else:
        print(f'{CSS_DIR=}')
        path = Path(CSS_DIR) / 'styles.css'
        return style(path.read_text())


def build_head(head, css_path):
    if not head:
        head = create_style(css_path)
    return metadata(head)


def build_table_w_hdr(title, table, btn=None):
    return page_head(title) + btn + table


def build_page(head, fnotes, menu, table_w_hdr, css_path):
    """
    Builds and returns an HTML page.
    """
    return html_doc(build_head(head, css_path)
                    + body(menu + table_w_hdr
                           + build_fnote_text(fnotes)))


def dset_to_html(dset: ds.DataSet, **kwargs) -> str:
    """
    Takes a dataset and returns an html table (maybe in a page)
    containing its data.
    """
    if _table_only(kwargs):
        return _build_table_only(dset)
    return _build_full_page(dset, kwargs)


def _build_full_page(dset, kwargs):
    fnotes = build_fnotes(dset, HTMLTableFootnotes())
    tbl_w_hdr = build_table_w_hdr(
        dset.name,
        build_table(dset, fnotes),
        kwargs.get(DOWNLOAD_BTN, '')
    )
    return build_page(
        kwargs.get(HEAD, ''),
        fnotes,
        kwargs.get(LOGO_MENU, ''),
        tbl_w_hdr,
        kwargs.get(CSS_PATH, None)
    )


def _build_table_only(dset: ds.DataSet):
    fnotes = build_fnotes(dset, HTMLTableFootnotes())
    return build_table(dset, fnotes)


def _table_only(kwargs):
    return not kwargs.get(FULL_PAGE, False)


class HTMLTableFootnotes(object):
    """
    Assists in adding footnotes to HTML table.
    """

    def __init__(self):
        self.fnotes: List[HTMLTableFootnote] = []

    def __str__(self):
        return " ".join([fnote.text for fnote in self.fnotes])

    def __iter__(self):
        for fnote in self.fnotes:
            yield fnote

    def update(self, col, col_text):
        matching_fnotes = [fnote for fnote in self.fnotes
                           if col_text in fnote.text]
        if matching_fnotes:
            matching_fnote = matching_fnotes[0]
            matching_fnote.col_nms.append(col.name)
            return

        fnote = HTMLTableFootnote(
            num=len(self.fnotes),
            col_nms=[col.name],
            text=col_text
        )
        self.fnotes.append(fnote)

    def get_by_col_nm(self, col_nm):
        matching_fnotes = [fnote for fnote in self.fnotes
                           if col_nm in fnote.col_nms]

        if not matching_fnotes:
            return

        return matching_fnotes[0]


class HTMLTableFootnote(object):
    """
    DataSet column footnote.

    Take note that a footnote may be assigned several columns. This is so that
    columns with identical footnote text may share the same footnote number.
    """

    def __init__(self,
                 num: int,
                 col_nms: List[str],
                 text: str):
        self.num = num
        self.col_nms = col_nms
        self.text = text
