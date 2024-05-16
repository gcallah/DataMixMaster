"""
Endpoints describing our infrastructure.
"""
import subprocess

from flask_restx import Namespace, Resource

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


def format_output(result: bytes):
    decoded = result.stdout.decode('utf-8')
    stripped = decoded.strip()
    return stripped.split('\n')


@api.route(f'/{SERVERS}/{MAP}')
class ServerMap(Resource):
    """
    Get a map of our servers.
    """
    def get(self):
        servers = srv.get_servers_map()
        return {SERVERS_KEY: servers}


@api.route(f'/{SERVERS}/{LOG}/{ACCESS}')
class AccessLog(Resource):
    """
    See the end of the access log.
    """
    def get(self):
        result = subprocess.run(f'tail {ALOG_LOC}', shell=True,
                                stdout=subprocess.PIPE)
        return {ALOG_KEY: format_output(result)}


@api.route(f'/{SERVERS}/{LOG}/{ERROR}')
class ErrorLog(Resource):
    """
    See the end of our error log.
    """
    def get(self):
        result = subprocess.run(f'tail {ELOG_LOC}', shell=True,
                                stdout=subprocess.PIPE)
        return {ELOG_KEY: format_output(result)}


@api.route(f'/{SERVERS}/{LOG}/{SERVER}')
class ServerLog(Resource):
    """
    See the end of our server log.
    """
    def get(self):
        result = subprocess.run(f'tail {SLOG_LOC}', shell=True,
                                stdout=subprocess.PIPE)
        return {SLOG_KEY: format_output(result)}
