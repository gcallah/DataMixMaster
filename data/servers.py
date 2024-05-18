
"""
This module provides data about what servers we are running.
"""

URL = 'url'
TYPE = 'type'
# types:
BACKEND = 'backend'
FRONTEND = 'frontend'
DB = 'db'

USE = 'use'
# uses:
PROD = 'prod'
DEV = 'dev'


SERVERS = {
    'FE_DMM': {
        URL: 'https://www.datamixmaster.com/',
        TYPE: FRONTEND,
        USE: PROD,
    },
    'FE_SFA': {
        URL: 'https://www.sfaknowledgehub.org/Home',
        TYPE: FRONTEND,
        USE: PROD,
    },
    'FE_STAGING': {
        URL: 'https://staging-kou-kou-web.herokuapp.com/',
        TYPE: FRONTEND,
        USE: DEV,
    },
    'BE_DMM': {
        URL: 'https://api.datamixmaster.com/',
        TYPE: BACKEND,
        USE: PROD,
    },
    'BE_SFA': {
        URL: 'http://sfaknowledgehub.pythonanywhere.com/',
        TYPE: BACKEND,
        USE: PROD,
    },
    'BE_STAGING': {
        URL: 'https://dmmstaging.pythonanywhere.com',
        TYPE: BACKEND,
        USE: DEV,
    },
    'MONGOB': {
        URL: 'https://koukoumongo1.yud9b.mongodb.net/',
        TYPE: DB,
        USE: PROD,
    },
}


def get_url(server):
    return SERVERS[server][URL]


def get_valid_servers():
    return list(SERVERS.keys())


def is_valid_server(server: str):
    return server in SERVERS


def get_servers_map():
    return SERVERS
