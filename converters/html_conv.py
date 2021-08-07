# Copyright © 2020 API MixMaster LLC. All rights reserved.

import html
import os

from pathlib import Path
from typing import List

import common.time_fmts as tfmt
from common.html_out import (
    par, td, th, tr, link, thead, table, tbody, body, html_doc, page_head,
    metadata, style
)

import source.data_set as ds

CSS_DIR = os.getenv("CSS_DIR", default="static/css")


def build_thead(dset: ds.DataSet, fnotes):
    """
    Builds HTML table head.
    """
    txt = th('')
    for col in dset.cols:
        col_nm = html.escape(col.name)
        fnote = fnotes.get_by_col_nm(col.name)
        if fnote:
            fnote_link = link(text=f'[{fnote.num}]',
                              dest=f'#section{fnote.num}')
            txt += th(col_nm + ' ' + fnote_link)
        else:
            txt += th(col_nm)
    return thead(tr(txt))


def build_tbody(dset: ds.DataSet):
    """
    Builds HTML table body.
    """
    txt = ""
    for index, row in dset.data.iterrows():
        if dset.dtype == ds.TIME_SERIES:
            date_format = tfmt.get_date_fmt(dset.stype)
            index = index.strftime(date_format)
        index = html.escape(str(index))
        trow = th(index)
        for elem in row:
            elem = html.escape(str(elem))
            trow += td(elem)
        txt += tr(trow)
    return tbody(txt)


def build_table(dset: ds.DataSet, fnotes):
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


def create_style(css_path):
    """
    Generate the page's style tag.
    """
    if css_path:
        page_css = link('',
                        dest=css_path,
                        attrs=dict(rel='stylesheet',
                                   type='text/css'))

    else:
        path = Path(CSS_DIR) / 'styles.css'
        page_css = path.read_text()
        page_css = style(page_css)
    return page_css


def build_head(head, css_path):
    if not head:
        head = create_style(css_path)
    return metadata(head)


def build_table_w_hdr(title, table, btn=None):
    return (page_head(title) + btn + table)


def build_page(dset: ds.DataSet, head, fnotes, menu, table_w_hdr, css_path):
    """
    Builds and returns an HTML page.
    """
    head = build_head(head, css_path)
    fnote_text = build_fnote_text(fnotes)
    bdy = body(menu + table_w_hdr + fnote_text)
    print(f"Returning in build_page w {head=}")
    return html_doc(head + bdy)


class HTMLFormatter(object):
    """
    Returns an HTML representation of a DataSet.

    We are turning this class into functions... one method at a time.
    Attributes
    ----------
    ds: DataSet
    page: bool
        If True, return an entire HTML page.
        If False, return only an HTML table.
    table: str
        Plain HTML table.
    logo: str
        Optional Logo which goes at the top of the file.
    menu: str
        HTML str for page menu bar.
    logo-menu: combo logo-menu section at top of page
    head: str
        Optional HTML head. (If not present, we use our default head.)
    css_path: str
        Full path to css file (ex. ~/path/to/file.css)
    """

    def __init__(self,
                 dset: ds.DataSet,
                 **kwargs):
        self.dset = dset
        self.page = kwargs.get('page', False)
        print(f"{self.page=}")
        self.fnotes = HTMLTableFootnotes()
        self.table: str = ''
        self.menu = kwargs.get('logo_menu', '')
        self.head = kwargs.get('head', '')
        self.css_path = kwargs.get('css_path', None)
        self.download_btn = kwargs.get('download_btn', '')

    def format(self) -> str:
        """
        Returns
        -------
        str
        """
        build_fnotes(self.dset, self.fnotes)
        self.table = build_table(self.dset, self.fnotes)
        if not self.page:
            return self.table
        table_w_hdr = build_table_w_hdr(self.dset.name, self.table,
                                        self.download_btn)
        return build_page(self.dset, self.head, self.fnotes, self.menu,
                          table_w_hdr, self.css_path)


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
