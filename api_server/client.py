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
MAIN_MENU = 'Main Menu'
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
SOLUTIONS = 'solutions'
ABOUT = 'about'
QUERY = 'query'
PAGE = 'page'

MAIN_MENU_CHOICES = [
    {
        URL: QUERY,
        METHOD: GET,
        TEXT: "Create a Report",
        DESCR: "Prepare a report using multiple data sources."
    },
    {
        URL: QUERY,
        METHOD: GET,
        TEXT: "Add a Data Source",
        DESCR: "Add a new data source to use in reports."
    },
    {
        URL: SOLUTIONS,
        METHOD: GET,
        TEXT: "Solutions",
        DESCR: "See how we can make the world your DataBase!"
    },
    {
        URL: ABOUT,
        METHOD: GET,
        TEXT: "Company",
        DESCR: "Read about our company."
    },
]

MENUBAR = 'menubar'
MENUBAR_PAGE = {
        TYPE: MENU,
        TITLE: MAIN_MENU,
        DEF: DEF_CHOICE,
        CHOICES: MAIN_MENU_CHOICES
    }

ABOUT_PAGE = {
    TYPE: TEXT,
    TITLE: "Our Founders",
    BODY: """
- President: Gene Callahan
- CEO: Sean Callahan
- Head of Software Development: Nathan Conroy
"""
}

QUERY_FORM = 'query/form'

TO_BE_BUILT = 'This feature coming soon!'
COMING_SOON_PAGE = {
    TYPE: TEXT,
    TITLE: TO_BE_BUILT,
    BODY: TO_BE_BUILT
}

PAGES = {
    MENUBAR: MENUBAR_PAGE,
    SOLUTIONS: COMING_SOON_PAGE,
    ABOUT: ABOUT_PAGE,
    QUERY: COMING_SOON_PAGE,
    QUERY_FORM: rparam.REPORT_PARAMS,
}
NOT_FOUND_MSG = "I'm sorry, this page does not exist."


def get_page(path):
    """
    Returns page information for given path.
    """
    print("In get_page")
    if path in PAGES:
        return PAGES[path]
    return NOT_FOUND_MSG, NOT_FOUND
