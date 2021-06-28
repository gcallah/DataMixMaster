# Copyright © 2020 API MixMaster LLC. All rights reserved.

import html
import os

from pathlib import Path
from typing import List

from source.data_set import DataSet
from source.constants import TIME_SERIES
from source.time_fmt import TYPE_TO_DATE_FORMAT
from common.html_out import (
    par, td, th, tr, link, thead, table, tbody, body, html_doc, page_head,
    metadata, style
)
from source.str_utils import cap_words

CSS_DIR = os.getenv("CSS_DIR", default="static/css")


class HTMLFormatter(object):
    """
    Returns an HTML representation of a DataSet.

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
                 ds: DataSet,
                 **kwargs):
        self.ds = ds
        self.page = kwargs.get('page', False)
        self.footnotes = HTMLTableFootnotes()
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
        self._build_footnotes()
        self._build_table()

        if not self.page:
            return self.table

        self._build_full_page()

        return self.full_page

    def _build_footnotes(self):
        cols = self.ds.cols
        for col in cols:
            text = self._get_footnote_text(col)
            self.footnotes.update(col, text)

    def _get_footnote_text(self, col):
        footnotes = []
        for k, v in col.footnotes.items():
            footnotes.append(f'{cap_words(k)}: {v}')
        text = '<br>'.join(footnotes)
        return text

    def _build_table(self):
        """
        Builds an HTML table.
        """
        self.table = table(self._build_thead() + self._build_tbody())

    def _build_fnote_text(self):
        fnote_text = ""
        for footnote in self.footnotes:
            fnote_text += par(f'[{footnote.num}] ' + footnote.text,
                              attrs=dict(id=f'section{footnote.num}'))
        return fnote_text

    def _build_thead(self):
        """
        Builds HTML table head.
        """
        txt = th('')
        for col in self.ds.cols:
            col_nm = html.escape(str(col.name))
            footnote = self.footnotes.get_by_col_nm(col.name)
            if footnote:
                fnote_link = link(text=f'[{footnote.num}]',
                                  dest=f'#section{footnote.num}')
                txt += th(col_nm + ' ' + fnote_link)
            else:
                txt += th(col_nm)

        txt = tr(txt)
        txt = thead(txt)

        return txt

    def _build_tbody(self):
        """
        Builds HTML table body.
        """
        txt = ""
        for index, row in self.ds.data.iterrows():
            if self.ds.dtype == TIME_SERIES:
                date_format = TYPE_TO_DATE_FORMAT[(self.ds.dtype,
                                                   self.ds.stype[1:])]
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
        table_w_header = (page_head(self.ds.name)
                          + self.download_btn + self.table)
        fnote_text = self._build_fnote_text()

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
        self.footnotes: List[HTMLTableFootnote] = []

    def __str__(self):
        return " ".join([fnote.text for fnote in self.footnotes])

    def __iter__(self):
        for fnote in self.footnotes:
            yield fnote

    def update(self, col, col_text):
        matching_footnotes = [fnote for fnote in self.footnotes
                              if col_text in fnote.text]
        if matching_footnotes:
            matching_footnote = matching_footnotes[0]
            matching_footnote.col_nms.append(col.name)
            return

        footnote = HTMLTableFootnote(
            num=len(self.footnotes),
            col_nms=[col.name],
            text=col_text
        )
        self.footnotes.append(footnote)

    def get_by_col_nm(self, col_nm):
        matching_footnotes = [fnote for fnote in self.footnotes
                              if col_nm in fnote.col_nms]

        if not matching_footnotes:
            return

        return matching_footnotes[0]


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
