"""
Endpoints describing our infrastructure.
"""
import subprocess

from http import HTTPStatus

from flask import request
from flask_restx import Namespace, Resource

import werkzeug.exceptions as wz

from backendcore.common.constants import AUTH
from backendcore.emailer.user_email import normalize_email
import backendcore.security.sec_manager2 as sm

import backendcore.api.common as acmn
from common.constants import EMAIL

import data.servers as srv

from api_server.consts import (
    ACCESS,
    ERROR,
    INFRA_DATA,
    LOG,
    MAP,
    SERVER,
    SERVERS,
    SERVERS_KEY,
)

LOG_DIR = '/var/log'
ACCESS_WILDCARD = f'*.{ACCESS}.log'
ALOG_LOC = f'{LOG_DIR}/{ACCESS_WILDCARD}'
ALOG_KEY = f'{ACCESS} {LOG}'
ERROR_WILDCARD = f'*.{ERROR}.log'
ELOG_LOC = f'{LOG_DIR}/{ERROR_WILDCARD}'
ELOG_KEY = f'{ERROR} {LOG}'
SERVER_WILDCARD = f'*.{SERVER}.log'
SLOG_LOC = f'{LOG_DIR}/{SERVER_WILDCARD}'
SLOG_KEY = f'{SERVER} {LOG}'

api = Namespace(INFRA_DATA, 'Getting data about our infrastructure.')
parser = api.parser()
parser.add_argument(AUTH, location='headers')


def format_output(result: bytes):
    decoded = result.stdout.decode('utf-8')
    stripped = decoded.strip()
    return stripped.split('\n')


def is_authorized(request):
    args = acmn.get_args_from_req(request)
    email = args.get(EMAIL, '')
    email = normalize_email(email)
    auth_key = acmn.get_auth_key_from_request(request)
    if not sm.is_permitted(sm.INFRA, sm.READ, user_id=email,
                           auth_key=auth_key):
        raise wz.Forbidden(f'Invalid email: {email} or auth_key')


@api.route(f'/{SERVERS}/{MAP}')
@api.expect(parser)
class ServerMap(Resource):
    """
    Get a map of our servers.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.FORBIDDEN, 'User has no access rights')
    @api.doc(params={EMAIL: 'Email address'})
    def get(self):
        is_authorized(request)
        servers = srv.get_servers_map()
        return {SERVERS_KEY: servers}


@api.route(f'/{SERVERS}/{LOG}/{ACCESS}')
@api.expect(parser)
class AccessLog(Resource):
    """
    See the end of the access log.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.FORBIDDEN, 'User has no access rights')
    @api.doc(params={EMAIL: 'Email address'})
    def get(self):
        is_authorized(request)
        result = subprocess.run(f'tail {ALOG_LOC}', shell=True,
                                stdout=subprocess.PIPE)
        return {ALOG_KEY: format_output(result)}


@api.expect(parser)
@api.route(f'/{SERVERS}/{LOG}/{ERROR}')
class ErrorLog(Resource):
    """
    See the end of our error log.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.FORBIDDEN, 'User has no access rights')
    @api.doc(params={EMAIL: 'Email address'})
    def get(self):
        is_authorized(request)
        result = subprocess.run(f'tail {ELOG_LOC}', shell=True,
                                stdout=subprocess.PIPE)
        return {ELOG_KEY: format_output(result)}


@api.expect(parser)
@api.route(f'/{SERVERS}/{LOG}/{SERVER}')
class ServerLog(Resource):
    """
    See the end of our server log.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.FORBIDDEN, 'User has no access rights')
    @api.doc(params={EMAIL: 'Email address'})
    def get(self):
        is_authorized(request)
        result = subprocess.run(f'tail {SLOG_LOC}', shell=True,
                                stdout=subprocess.PIPE)
        return {SLOG_KEY: format_output(result)}
