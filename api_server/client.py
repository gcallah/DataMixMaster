# Copyright © 2020 API MixMaster LLC. All rights reserved.
"""
Module for driving the client's user interface.
These are HATEOAS methods: we send menus and so forth to
the client. Our implementation of HATEOAS is spotty at present.

These should not be collected in one place: "What we send to the
client" is a terrible organizational principle. They are
being re-organized at present.
"""
from http.client import NOT_FOUND

import report.rpt_params as rparam

TYPE = 'type'
MENU = 'menu'
FORM = 'form'
METHOD = 'method'
DESCR = 'descr'
TEXT = 'text'
GET = 'get'
URL = 'url'
TITLE = 'title'
BODY = 'body'
DEF = 'default'
DEF_CHOICE = "0"
CHOICES = 'choices'
PAGE = 'page'


QUERY_FORM = 'query/form'

TO_BE_BUILT = 'This feature coming soon!'
COMING_SOON_PAGE = {
    TYPE: TEXT,
    TITLE: TO_BE_BUILT,
    BODY: TO_BE_BUILT
}

PAGES = {
    QUERY_FORM: rparam.REPORT_PARAMS,
}
NOT_FOUND_MSG = "I'm sorry, this page does not exist."


def get_page(path):
    """
    Returns page information for given path.
    """
    if path in PAGES:
        return PAGES[path]
    return NOT_FOUND_MSG, NOT_FOUND
