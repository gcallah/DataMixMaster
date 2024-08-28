
"""
This module provides data about what servers we are running.
"""

URL = 'url'
TYPE = 'type'
NAME = 'name'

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
        NAME: 'DataMixMaster',
    },
    'FE_SFA': {
        URL: 'https://www.sfaknowledgehub.org/',
        TYPE: FRONTEND,
        USE: PROD,
        NAME: 'SFA Knowledge Hub',
    },
    'FE_STAGING': {
        URL: 'https://staging-kou-kou-web.herokuapp.com/',
        TYPE: FRONTEND,
        USE: DEV,
        NAME: 'DataMixMaster',
    },
    'FE_COSMOS': {
        URL: 'http://cosmosandtaxis.pythonanywhere.com',
        TYPE: FRONTEND,
        USE: PROD,
        NAME: 'Cosmos + Taxis',
    },
    'BE_DMM': {
        URL: 'https://api.datamixmaster.com/',
        TYPE: BACKEND,
        USE: PROD,
        NAME: 'DataMixMaster',
    },
    'BE_SFA': {
        URL: 'http://sfaknowledgehub.pythonanywhere.com/',
        TYPE: BACKEND,
        USE: PROD,
        NAME: 'SFA Knowledge Hub',
    },
    'BE_STAGING': {
        URL: 'https://dmmstaging.pythonanywhere.com',
        TYPE: BACKEND,
        USE: DEV,
        NAME: 'DataMixMaster',
    },
    'BE_COSMOS': {
        URL: 'http://cosmosandtaxis.pythonanywhere.com',
        TYPE: BACKEND,
        USE: PROD,
        NAME: 'Cosmos + Taxis',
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
