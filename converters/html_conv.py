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
    return tr(txt) + thead(txt)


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
    full_page: str
        HTML page with CSS.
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
        self.fnotes = HTMLTableFootnotes()
        self.table: str = ''
        self.full_page: str = ''
        self.logo_menu = kwargs.get('logo_menu', '')
        self.head = kwargs.get('head', '')
        self.css_path = kwargs.get('css_path', None)
        self.download_btn = kwargs.get('download_btn', '')

    def format(self) -> str:
        """
        Returns
        -------
        str
        """
        self._build_fnotes()
        self._build_table()

        if not self.page:
            return self.table

        self._build_full_page()

        return self.full_page

    def _build_fnotes(self):
        for col in self.dset.cols:
            text = get_fnote_text(col)
            self.fnotes.update(col, text)

    def _build_table(self):
        """
        Builds an HTML table.
        """
        self.table = table(build_thead(self.dset, self.fnotes)
                           + self._build_tbody())

    def _build_tbody(self):
        """
        Builds HTML table body.
        """
        txt = ""
        for index, row in self.dset.data.iterrows():
            if self.dset.dtype == ds.TIME_SERIES:
                date_format = tfmt.get_date_fmt(self.dset.stype)
                index = index.strftime(date_format)
            index = html.escape(str(index))
            trow = th(index)
            for elem in row:
                elem = html.escape(str(elem))
                trow += td(elem)

            trow = tr(trow)
            txt += trow

        txt = tbody(txt)
        return txt

    def _build_full_page(self):
        """
        Builds full HTML page.
        """
        table_w_header = (page_head(self.dset.name)
                          + self.download_btn + self.table)
        fnote_text = build_fnote_text(self.fnotes)

        head = self._build_head()
        bdy = body(self.logo_menu
                   + table_w_header
                   + fnote_text)

        self.full_page = html_doc(head + bdy)

    def _build_head(self):
        if not self.head:
            self.head = self._get_style()

        return metadata(self.head)

    def _get_style(self):
        """
        Prepend a style tag to the body.
        """
        if self.css_path:
            page_css = link('',
                            dest=self.css_path,
                            attrs=dict(rel='stylesheet',
                                       type='text/css'))

        else:
            path = Path(CSS_DIR) / 'styles.css'
            page_css = path.read_text()
            page_css = style(page_css)

        return page_css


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
