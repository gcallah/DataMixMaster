"""
Endpoints dealing with security.
"""
from http import HTTPStatus

import werkzeug.exceptions as wz

from flask_restx import Namespace, Resource

import security.sec_manager as sm

from api_server.consts import (
    RETRIEVE,
    SEC_MANAGER,
    SEC_MANAGER_KEY,
)

api = Namespace(SEC_MANAGER, 'Cyber Security info.')


@api.route(f'/{RETRIEVE}/<name>')
class RetrieveProtocol(Resource):
    """
    Get a map of our servers.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Protocol not found')
    def get(self, name):
        prot = sm.fetch_by_key(name)
        if not prot:
            raise wz.NotFound(f'No security protocol with {name=}')
        return {SEC_MANAGER_KEY: prot.to_json()}
