"""
Endpoints dealing with security.
"""
from http import HTTPStatus

import werkzeug.exceptions as wz

from flask import request
from flask_restx import Namespace, Resource

import security.sec_manager as sm

from api_server.consts import (
    IS_VALID,
    RETRIEVE,
    SEC_MANAGER,
    SEC_MANAGER_KEY,
)

import common.api_common as acmn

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


@api.route(f'/{IS_VALID}/<protocol>/<action>/<user>')
class IsValidUser(Resource):
    """
    Get a map of our servers.
    """
    @api.response(HTTPStatus.OK, 'Success')
    def get(self, protocol, action, user):
        auth_key = acmn.get_auth_key_from_request(request)
        return {IS_VALID: sm.is_valid_user(protocol, action, user, auth_key)}
