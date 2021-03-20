# Copyright © 2020 API MixMaster LLC. All rights reserved.
"""
Module for driving the client's user interface.
"""

TYPE = 'type'
MENU = 'menu'
MAIN_MENU = 'Main Menu'
METHOD = 'method'
DESCR = 'descr'
TEXT = 'text'
GET = 'get'
URL = 'url'
TITLE = 'title'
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


def get_menubar():
    return {
        TYPE: MENU,
        TITLE: MAIN_MENU,
        DEF: DEF_CHOICE,
        CHOICES: MAIN_MENU_CHOICES,
    }
