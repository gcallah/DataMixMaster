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


QUERY_FORM = 'query/form'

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
