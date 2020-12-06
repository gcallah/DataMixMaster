"""
html_out.py
This module contains code to output html. It helps us create the
look-and-feel of our web pages in a single place.
"""

CLOSE_PAR = "</p>"


def par(text, attrs=None):
    open_tag = "<p" + attrs_to_str(attrs) + ">"
    return open_tag + text + CLOSE_PAR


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
