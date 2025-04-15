"""
Endpoints describing our infrastructure.
"""
import subprocess

from http import HTTPStatus

from flask import request
from flask_restx import Namespace, Resource

import werkzeug.exceptions as wz

from backendcore.emailer.user_email import normalize_email
import backendcore.security.sec_manager2 as sm
from backendcore.security.constants import INFRA

import backendcore.api.common as acmn
from common.constants import EMAIL

import data.servers as srv

from api_server.consts import (
    ACCESS,
    ERROR,
    INFRA_DATA,
    LOG,
    MAP,
    PASS_PHRASE,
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


def format_output(result: bytes):
    decoded = result.stdout.decode('utf-8')
    stripped = decoded.strip()
    return stripped.split('\n')


def is_authorized(request):
    print('Authorizing server map access.')
    args = acmn.get_args_from_req(request)
    email = args.get(EMAIL, '')
    email = normalize_email(email)
    phrase = args.get(PASS_PHRASE, '')
    return sm.is_permitted(INFRA, sm.READ, user_id=email, phrase=phrase)


@api.route(f'/{SERVERS}/{MAP}')
class ServerMap(Resource):
    """
    Get a map of our servers.
    """
    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.FORBIDDEN.value, 'User has no access rights')
    @api.doc(params={EMAIL: 'Email address'})
    def get(self):
        if not is_authorized(request):
            raise wz.Forbidden('Access forbidden')
        servers = srv.get_servers_map()
        return {SERVERS_KEY: servers}


@api.route(f'/{SERVERS}/{LOG}/{ACCESS}')
class AccessLog(Resource):
    """
    See the end of the access log.
    """
    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.FORBIDDEN.value, 'User has no access rights')
    @api.doc(params={EMAIL: 'Email address', PASS_PHRASE: 'Pass phrase'})
    def get(self):
        if not is_authorized(request):
            raise wz.Forbidden('Access forbidden')
        result = subprocess.run(f'tail {ALOG_LOC}', shell=True,
                                stdout=subprocess.PIPE)
        return {ALOG_KEY: format_output(result)}


@api.route(f'/{SERVERS}/{LOG}/{ERROR}')
class ErrorLog(Resource):
    """
    See the end of our error log.
    """
    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.FORBIDDEN.value, 'User has no access rights')
    @api.doc(params={EMAIL: 'Email address', PASS_PHRASE: 'Pass phrase'})
    def get(self):
        if not is_authorized(request):
            raise wz.Forbidden('Access forbidden')
        result = subprocess.run(f'tail {ELOG_LOC}', shell=True,
                                stdout=subprocess.PIPE)
        return {ELOG_KEY: format_output(result)}


@api.route(f'/{SERVERS}/{LOG}/{SERVER}')
class ServerLog(Resource):
    """
    See the end of our server log.
    """
    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.FORBIDDEN.value, 'User has no access rights')
    @api.doc(params={EMAIL: 'Email address', PASS_PHRASE: 'Pass phrase'})
    def get(self):
        if not is_authorized(request):
            raise wz.Forbidden('Access forbidden')
        result = subprocess.run(f'tail {SLOG_LOC}', shell=True,
                                stdout=subprocess.PIPE)
        return {SLOG_KEY: format_output(result)}
