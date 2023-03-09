
"""
This module provides data about what frontends we are running.
"""

URL = 'url'


FRONTENDS = {
    'PROD': {URL: 'https://www.datamixmaster.com/'},
    'SFA': {URL: 'https://sfa-frontend.herokuapp.com/'},
    'STAGING': {URL: 'https://staging-kou-kou-web.herokuapp.com/'},
}


def get_valid_frontends():
    return list(FRONTENDS.keys())


def is_valid_frontend(frend: str):
    return frend in FRONTENDS


def get_frontends_map():
    return FRONTENDS
