# Copyright © 2020 API MixMaster LLC. All rights reserved.
"""
html_out.py
This module contains code to output html. It helps us create the
look-and-feel of our web pages in a single place.
"""

HTML_TAG = 'html'
HEAD = 'head'
STYLE = 'style'
BODY = 'body'
PAR = 'p'
TABLE = 'table'
THEAD = 'thead'
TBODY = 'tbody'
TH = 'th'
TD = 'td'
TR = 'tr'
DIV = 'div'
A = 'a'
HREF = 'href'
H1 = 'h1'
CLASS = 'class'
BUTTON = 'button'
BUTTON_TYPE = 'button'
DROPDOWN_CLS = 'dropdown'
DROPDOWN_BTN_CLS = 'dropbtn'
DROP_ITEMS_CLS = 'dropdown-content'
DOWNLOAD = 'download'
DOWNLOAD_CLASS = 'download'
TYPE = 'type'
DOCTYPE = '<!DOCTYPE html>'


def _add_attr(attr, val, attrs):
    """
    Add `attr` to existing `attrs` or if `attrs` is None
    create new dict with `attr` in it.
    """
    if attrs is None:
        attrs = {}
    attrs[attr] = val
    return attrs


def html_doc(text, attrs=None):
    """
    Return text surrounded by HTML tag, possibly including attrs.
    NOTE: Doctype ought to come before HTML tag.
    """
    return f'{DOCTYPE}\n{tag_wrap(HTML_TAG, text, attrs=attrs)}'


def metadata(text, attrs=None):
    """
    Return text tagged with HEAD, possibly including attrs.
    """
    return tag_wrap(HEAD, text, attrs=attrs)


def style(text, attrs=None):
    """
    Return text tagged with HEAD, possibly including attrs.
    """
    return tag_wrap(STYLE, text, attrs=attrs)


def body(text, attrs=None):
    """
    Return text tagged with THEAD, possibly including attrs.
    """
    return tag_wrap(BODY, text, attrs=attrs)


def par(text, attrs=None):
    """
    Return text tagged with PAR, possibly including attrs.
    """
    return tag_wrap(PAR, text, attrs=attrs)


def page_head(text):
    """
    What we put at the top of HTML pages.
    """
    return tag_wrap(H1, text)


def drop_items(text, attrs=None):
    """
    Our standard dropdown button.
    """
    return div(text, class_=DROP_ITEMS_CLS, attrs=attrs)


def button(text, attrs=None):
    """

    """
    return tag_wrap(BUTTON, text, attrs=attrs)


def drop_button(text, attrs=None):
    """
    Our standard dropdown button.
    """
    return tag_wrap(BUTTON, text,
                    attrs=_add_attr(CLASS, DROPDOWN_BTN_CLS, attrs))


def link(text, dest, attrs=None):
    """
    Create an HTML link around `text` heading to `dest`.
    """
    return tag_wrap(A, text, attrs=_add_attr(HREF, dest, attrs))


def download(text, file, attrs=None):
    """
    Create a button to download a file.

    Parameters
    ----------
    text : str
        The button's text.
    file : str
        Path to the button.
    attrs : dict
        Additional download button link attributes.
    """
    attrs = _add_attr(DOWNLOAD, file, attrs)
    attrs = _add_attr(HREF, file, attrs)
    return tag_wrap(A,
                    button(text, attrs={TYPE: BUTTON_TYPE,
                                        CLASS: DOWNLOAD_CLASS}),
                    attrs=attrs)


def dropdown_div(text, attrs=None):
    """
    Wrap text in a dropdown div.
    """
    return div(text, class_=DROPDOWN_CLS, attrs=attrs)


def div(text, class_, attrs=None):
    """
    Wrap text in a div tag.
    """
    return tag_wrap(DIV, text, attrs=_add_attr(CLASS, class_, attrs))


def table(text, attrs=None):
    """
    Return text tagged with TABLE, possibly including attrs.
    """
    return tag_wrap(TABLE, text, attrs=attrs)


def thead(text, attrs=None):
    """
    Return text tagged with THEAD, possibly including attrs.
    """
    return tag_wrap(THEAD, text, attrs=attrs)


def tbody(text, attrs=None):
    """
    Return text tagged with TBODY, possibly including attrs.
    """
    return tag_wrap(TBODY, text, attrs=attrs)


def th(text, attrs=None):
    """
    Return text tagged with TH, possibly including attrs.
    """
    return tag_wrap(TH, text, attrs=attrs)


def td(text, attrs=None):
    """
    Return text tagged with TD, possibly including attrs.
    """
    return tag_wrap(TD, text, attrs=attrs)


def tr(text, attrs=None):
    """
    Return text tagged with TR, possibly including attrs.
    """
    return tag_wrap(TR, text, attrs=attrs)


def attrs_to_str(attrs):
    """
    Add arbitrary attributes to a tag. If there are none,
    return an empty string.

    Attributes
    ----------
    attrs : str
        Attributes are added to the tag in the form "<key>=<value> ".
        If attribute value is None, only "<key> " is added to the tag.
    """
    if attrs is None:
        return ''

    attr_str = ' '
    for k, v in attrs.items():
        if v:
            attr_str += f'{k}="{v}" '
        else:
            attr_str += f'{k} '
    return attr_str


def open_tag(tag, attrs=None):
    """
    Generate open tag.
    """
    return "<" + tag + attrs_to_str(attrs) + ">"


def close_tag(tag):
    """
    Generate close tag.
    """
    return "</" + tag + ">"


def tag_wrap(tag, text, attrs=None, newline=True):
    """
    General routine for tagging some text with `tag` and
    possibly including `attrs`.
    """
    end = "\n" if newline else ""
    return open_tag(tag, attrs) + text + close_tag(tag) + end
