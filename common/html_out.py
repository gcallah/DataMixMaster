"""
html_out.py
This module contains code to output html. It helps us create the
look-and-feel of our web pages in a single place.
"""

PAR = 'p'
TD = 'td'
TH = 'th'
TR = 'tr'


def par(text, attrs=None):
    """
    Return text tagged with PAR, possibly including attrs.
    """
    return tag_wrap(PAR, text, attrs=attrs)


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


def tag_wrap(tag, text, attrs=None):
    """
    General routine for tagging some text with `tag` and
    possibly including `attrs`.
    """
    return open_tag(tag, attrs) + text + close_tag(tag)


def open_tag(tag, attrs=None):
    return "<" + tag + attrs_to_str(attrs) + ">"


def close_tag(tag):
    """
    Generate close tag.
    """
    return "</" + tag + ">"


def attrs_to_str(attrs):
    """
    Add arbitrary attributes to a tag. If there are none,
    return an empty string.
    """
    if attrs is None:
        return ''
    attr_str = ' '
    for k, v in attrs.items():
        attr_str += f'{k}="{v}" '
    return attr_str
