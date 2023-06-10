"""
Aggregate all of the api namespaces.
"""

from flask_restx import Api
from api_server.apis.api_data import api as api_data
from api_server.apis.dmm_data import api as dmm_data
from api_server.apis.geo_data import api as geo_data
from api_server.apis.hmda_data import api as hmda_data
from api_server.apis.infra import api as infra
from api_server.apis.user_data import api as user_data

from api_server.apis.user_data import (
    NEW_RECIPS_KEY,
    PW_RESET_TOK,
    RESET_PW,
    RPT_RECIPS,
    VALID_KEY,
)

AUTH_KEY = 'Auth-Key'

SWAG_AUTH_TYPE_FIELD = 'type'
SWAG_AUTH_TYPE = 'apiKey'
SWAG_AUTH_LOC_FIELD = 'in'
SWAG_AUTH_LOC = 'in'
SWAG_AUTH_NM_FIELD = 'name'
authorizations = {
    AUTH_KEY: {
        SWAG_AUTH_TYPE_FIELD: SWAG_AUTH_TYPE,
        SWAG_AUTH_LOC_FIELD: SWAG_AUTH_LOC,
        SWAG_AUTH_NM_FIELD: AUTH_KEY
    }
}

api = Api(
    title='DataMixMaster API Server',
    version='1.0',
    description='A service for aggregating data sources.',
    contact={
        'email': 'gcallah@mac.com',
        'name': 'Gene Callahan',
    },
    authorizations=authorizations,
)

api.add_namespace(api_data)
api.add_namespace(dmm_data)
api.add_namespace(geo_data)
api.add_namespace(hmda_data)
api.add_namespace(infra)
api.add_namespace(user_data)


def get_api_obj():
    return api
