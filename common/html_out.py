"""
html_out.py
This module contains code to output html. It helps us create the
look-and-feel of our web pages in a single place.
"""


def par(text, css_class=None):
    if css_class is not None:
        open_tag = "<p class={}>".format(css_class)
    else:
        open_tag = "<p>"
    return open_tag + text + "</p>"
