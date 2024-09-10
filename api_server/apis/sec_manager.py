"""
Endpoints dealing with security.
"""
from http import HTTPStatus

import werkzeug.exceptions as wz

from flask import request
from flask_restx import Namespace, Resource

from backendcore.common.constants import AUTH
from backendcore.emailer.user_email import normalize_email
import backendcore.security.sec_manager as sm
import backendcore.security.sec_manager2 as sm2

from api_server.consts import (
    IS_VALID,
    RETRIEVE,
    SEC_MANAGER,
    SEC_MANAGER_KEY,
)

import backendcore.api.common as acmn

api = Namespace(SEC_MANAGER, 'Cyber Security info.')
parser = api.parser()
parser.add_argument(AUTH, location='headers')


@api.route(f'/{RETRIEVE}/<protocol>')
class RetrieveProtocol(Resource):
    """
    Get a map of our servers.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Protocol not found')
    def get(self, protocol):
        prot = sm2.fetch_by_key(protocol)
        if not prot:
            raise wz.NotFound(f'No security protocol with {protocol=}')
        return {SEC_MANAGER_KEY: prot.to_json()}


@api.route(f'/{IS_VALID}/<protocol>/<action>/<user>')
@api.expect(parser)
class IsValidUser(Resource):
    """
    Get a map of our servers.
    """
    @api.response(HTTPStatus.OK, 'Success')
    def get(self, protocol, action, user):
        try:
            auth_key = acmn.get_auth_key_from_request(request)
        except ValueError as e:
            raise wz.NotAcceptable(str(e))
        user = normalize_email(user)
        return {IS_VALID: sm.is_valid_user(protocol, action, user, auth_key)}
