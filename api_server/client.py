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
import api_server.run_query as rq

TYPE = 'type'
MENU = 'menu'
FORM = 'form'
NAME = 'name'
VAL = 'val'
LOWVAL = 'lowval'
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
LIST = 'list'
STR = 'str'
PAGE = 'page'
BOOL = 'bool'

MAIN_MENU_CHOICES = {
    "0": {
        URL: QUERY,
        METHOD: GET,
        TEXT: "Create a Report",
        DESCR: "Prepare a report using multiple data sources."
    },
    "1": {
        URL: SOLUTIONS,
        METHOD: GET,
        TEXT: "Solutions",
        DESCR: "See how we can make the world your DataBase!"
    },
    "2": {
        URL: ABOUT,
        METHOD: GET,
        TEXT: "Company",
        DESCR: "Read about our company."
    },
}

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
REPORT_PARAMS = {
    TYPE: FORM,
    TITLE: '',
    FORM: [
        {
            NAME: 'api_ids',
            TYPE: 'int',
            LIST: True,
            VAL: [],
            LOWVAL: 0
        },
        {
            NAME: 'fmt',
            TYPE: STR,
            VAL: 'html'
        },
        {
            NAME: 'page',
            TYPE: BOOL,
            VAL: False
        },
        {
            NAME: 'freq',
            TYPE: STR,
            VAL: None
        },
        {
            NAME: 'origin',
            TYPE: STR,
            VAL: None
        },
        {
            NAME: rq.SORT,
            TYPE: STR,
            VAL: None
        },
        {
            NAME: rq.FILTER,
            TYPE: STR,
            VAL: rq.STRIP_NAN
        }
    ],
    URL: "/fetch_data",
    METHOD: "GET"
}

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
    QUERY_FORM: REPORT_PARAMS,
}
NOT_FOUND_MSG = "I'm sorry, this page does not exist."


def get_page(path):
    """
    Returns page information for given path.
    """
    if path in PAGES:
        return PAGES[path]
    return NOT_FOUND_MSG, NOT_FOUND
