# Copyright © 2020 API MixMaster LLC. All rights reserved.

import html
import os

from pathlib import Path

from source.data_set import DataSet

conv_dir = os.getenv("CONV_DIR", default="static/styles")


class HTMLFormatter(object):

    def __init__(self,
                 ds: DataSet,
                 page: bool):
        """
        Returns an HTML representation of a DataSet.

        Attributes
        ----------
        ds: DataSet
        page: bool
            If True, return an entire HTML page.
            If False, return only an HTML table.
        """
        self.ds = ds
        self.page = page

    def format(self) -> str:
        """
        Returns
        -------
        str
        """
        self.ds.data.to_html()
        table = self._build_table()

        if not self.page:
            return table

        body = self._build_body(table)
        ret = self._style_page(body)
        ret = self._tag('html', ret)

        return ret

    def _build_table(self):
        """
        Builds an HTML table.
        """
        thead = self._build_thead()
        tbody = self._build_tbody()

        return self._tag('table', thead + tbody)

    def _build_thead(self):
        """
        Builds HTML table head.
        """
        thead = self._tag('th', '')
        for col in self.ds.cols:
            thead += self._tag('th', col.name)

        thead = self._tag('tr', thead)
        thead = self._tag('thead', thead)

        return thead

    def _build_tbody(self):
        """
        Builds HTML table body.
        """
        tbody = ""
        for index, row in self.ds.data.iterrows():
            trow = self._tag('th', index)
            for elem in row:
                trow += self._tag('td', elem)
            trow = self._tag('tr', trow)
            tbody += trow

        tbody = self._tag('tbody', tbody)
        return tbody

    def _build_body(self, table):
        """
        Builds body for HTML page.
        """
        title = html.escape(self.ds.name)
        txt = self._header(level=1, txt=title) + table
        return self._tag('body', txt)

    @staticmethod
    def _header(level: int, txt: str):
        """
        Builds HTML page header.
        """
        return HTMLFormatter._tag(f'h{level}', txt)

    @staticmethod
    def _style_page(body, page_css: str = None):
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
        if not page_css:
            path = Path(conv_dir) / 'def_conv.css'
            page_css = path.read_text()

        page_css = HTMLFormatter._tag('style', page_css)

        return page_css + body

    @staticmethod
    def _tag(tag, txt, attributes: dict = None):
        """
        Surrounds txt with a tag.

        <tag>txt</tag>

        """
        if not attributes:
            return f'<{tag}>{txt}</{tag}>'

        attributes_str = ''
        for k, v in attributes.items():
            attributes_str += f'{k}="{v}" '
        attributes_str.strip()

        return f'<{tag} {attributes}>{txt}</{tag}>'
