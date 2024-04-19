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
    VALID,
)

api = Namespace(SEC_MANAGER, 'Cyber Security info.')


@api.route(f'/{RETRIEVE}/<protocol>')
class RetrieveProtocol(Resource):
    """
    Get a map of our servers.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Protocol not found')
    def get(self, protocol):
        prot = sm.fetch_by_key(protocol)
        if not prot:
            raise wz.NotFound(f'No security protocol with {protocol=}')
        return {SEC_MANAGER_KEY: prot.to_json()}


@api.route(f'/{VALID}/<protocol>/<action>/<user>')
class IsValidUser(Resource):
    """
    Get a map of our servers.
    """
    @api.response(HTTPStatus.OK, 'Success')
    def get(self, protocol, action, user):
        return {VALID: sm.is_valid_user(protocol, action, user)}
