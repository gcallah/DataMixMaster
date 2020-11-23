# Copyright © 2020 API MixMaster LLC. All rights reserved.

import html
import os

from pathlib import Path

from source.data_set import DataSet

conv_dir = os.getenv("CONV_DIR", default="static/styles")


def to_html(ds: DataSet, page=True):
    table = _build_table(ds)

    if page:
        body = _build_body(ds, table)
        ret = _style_page(body)
        ret = _tag('html', ret)
    else:
        ret = table

    return ret


def _build_table(ds: DataSet):
    thead = _build_thead(ds)
    tbody = _build_tbody(ds)

    return _tag('table', thead + tbody)


def _build_thead(ds: DataSet):
    thead = _tag('th', '')
    for col in ds.cols:
        thead += _tag('th', col.name)

    thead = _tag('tr', thead)
    thead = _tag('thead', thead)

    return thead


def _build_tbody(ds: DataSet):
    tbody = ""
    for index, row in ds.data.iterrows():
        trow = _tag('th', index)
        for elem in row:
            trow += _tag('td', elem)
        trow = _tag('tr', trow)
        tbody += trow

    tbody = _tag('tbody', tbody)
    return tbody


def _build_body(ds, table):
    title = html.escape(ds.name)
    txt = _header(level=1, txt=title) + table
    return _tag('body', txt)


def _header(level: int, txt: str):
    return _tag(tag=f'h{level}',
                txt=txt)


def _style_page(body, page_css: str = None):
    """
    Prepend a style tag to the body.

    Attributes
    ----------
    body : str
        The html page's body.
    page_css : str
        A css-formatted string. <style> tags should not be in it as they are
        added in this method.
    """
    if not page_css:
        path = Path(conv_dir) / 'def_conv.css'
        page_css = path.read_text()

    page_css = _tag('style', page_css)

    return page_css + body


def _tag(tag, txt):
    """
    Surrounds txt with a tag.

    <tag>txt</tag>

    """
    return f'<{tag}>{txt}</{tag}>'
