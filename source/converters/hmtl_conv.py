# Copyright © 2020 API MixMaster LLC. All rights reserved.

import html
import os

from pathlib import Path
from typing import List

from source.data_set import DataSet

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
        self.logo = kwargs.get('logo', '')
        self.menu = kwargs.get('menu', '')
        self.head = kwargs.get('head', '')
        self.css_path = kwargs.get('css_path', None)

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
            footnotes.append(f'{k}: {v}')
        text = '<br>'.join(footnotes)
        return text

    def _build_table(self):
        """
        Builds an HTML table.
        """
        thead = self._build_thead()
        tbody = self._build_tbody()

        self.table = self._tag('table', thead + tbody)

    def _build_fnote_text(self):
        fnote_text = ""
        for footnote in self.footnotes:
            fnote_text += self._tag(
                'p',
                f'[{footnote.num}] ' + footnote.text,
                attributes=dict(id=f'section{footnote.num}')
            )
        return fnote_text

    def _build_thead(self):
        """
        Builds HTML table head.
        """
        thead = self._tag('th', '')
        for col in self.ds.cols:
            col_nm = html.escape(col.name)
            footnote = self.footnotes.get_by_col_nm(col.name)
            if footnote:
                fnote_link = self._tag(
                    'a',
                    f'[{footnote.num}]',
                    attributes={'href': f'#section{footnote.num}'})
                thead += self._tag('th', col_nm + ' ' + fnote_link)
            else:
                thead += self._tag('th', col_nm)

        thead = self._tag('tr', thead)
        thead = self._tag('thead', thead)

        return thead

    def _build_tbody(self):
        """
        Builds HTML table body.
        """
        tbody = ""
        for index, row in self.ds.data.iterrows():
            index = html.escape(str(index))
            trow = self._tag('th', index)

            for elem in row:
                elem = html.escape(str(elem))
                trow += self._tag('td', str(elem))

            trow = self._tag('tr', trow)
            tbody += trow

        tbody = self._tag('tbody', tbody)
        return tbody

    def _build_full_page(self):
        """
        Builds full HTML page.
        """
        table_w_header = self._header(level=1, txt=self.ds.name) + self.table
        fnote_text = self._build_fnote_text()

        head = self._build_head()
        body = self._tag('body',
                         self.logo + self.menu + table_w_header + fnote_text)

        self.full_page = self._tag('html', head + body)

    @staticmethod
    def _header(level: int, txt: str):
        """
        Builds HTML page header.
        """
        return HTMLFormatter._tag(f'h{level}', txt)

    def _build_head(self):
        if not self.head:
            self.head = self._get_style()

        return self._tag('head', self.head)

    def _get_style(self):
        """
        Prepend a style tag to the body.

        Attributes
        ----------
        body : str
            The html page's body.
        page_css : str
            A css-formatted string. <style> tags should not be in it as they
            are added in this method.
        """
        if self.css_path:
            page_css = self._tag('link',
                                 txt='',
                                 attributes=dict(href=self.css_path,
                                                 rel='stylesheet',
                                                 type='text/css'))

        else:
            path = Path(CSS_DIR) / 'def_conv.css'
            page_css = path.read_text()
            page_css = HTMLFormatter._tag('style', page_css)

        return page_css

    @staticmethod
    def _tag(tag, txt, attributes: dict = None):
        """
        Surrounds txt with a tag.
        """
        if not attributes:
            return f'<{tag}>{txt}</{tag}>'

        attributes_str = ''
        for k, v in attributes.items():
            attributes_str += f'{k}="{v}" '
        attributes_str.strip()

        return f'<{tag} {attributes_str}>{txt}</{tag}>'


class HTMLTableFootnotes(object):
    """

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

    """

    def __init__(self,
                 num: int,
                 col_nms: List[str],
                 text: str):
        self.num = num
        self.col_nms = col_nms
        self.text = text
