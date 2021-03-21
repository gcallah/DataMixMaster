# Copyright © 2020 API MixMaster LLC. All rights reserved.
"""
Module for driving the client's user interface.
"""
from http.client import NOT_FOUND

TYPE = 'type'
MENU = 'menu'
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
MAIN_MENU_CHOICES = {
    "0": {
        URL: "/solutions",
        METHOD: GET,
        TEXT: "Solutions",
        DESCR: "See how we can make the world your DataBase!"
    },
    "1": {
        URL: "/about",
        METHOD: GET,
        TEXT: "Company",
        DESCR: "Read about our company."
    },
    "2": {
        URL: "/query",
        METHOD: GET,
        TEXT: "Queries",
        DESCR: "Experiment with KouKou!"
    },
    "3": {
        URL: "/pricing",
        METHOD: GET,
        TEXT: "Pricing",
        DESCR: "Explore our pricing options."
    },
}

MENUBAR = 'menubar'
MENUBAR_PAGE = {
        TYPE: MENU,
        TITLE: MAIN_MENU,
        DEF: DEF_CHOICE,
        CHOICES: MAIN_MENU_CHOICES
    }

SOLUTIONS = 'solutions'
ABOUT = 'about'
QUERY = 'query'
TO_BE_BUILT = 'This feature coming soon!'
COMING_SOON_PAGE = {
    TYPE: TEXT,
    TITLE: TO_BE_BUILT,
    BODY: TO_BE_BUILT
}
PAGES = {
    MENUBAR: MENUBAR_PAGE,
    SOLUTIONS: COMING_SOON_PAGE,
    ABOUT: COMING_SOON_PAGE,
    QUERY: COMING_SOON_PAGE
}
NOT_FOUND_MSG = "I'm sorry, this page does not exist."


def get_page(path):
    """
    Returns page information for given path.
    """
    if path in PAGES:
        return PAGES[path]
    return NOT_FOUND_MSG, NOT_FOUND
