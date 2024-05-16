"""
Endpoints describing our infrastructure.
"""
import subprocess

from flask_restx import Namespace, Resource

import data.servers as srv

from api_server.consts import (
    ERROR,
    INFRA_DATA,
    LOG,
    MAP,
    SERVERS,
    SERVERS_KEY,
)

LOG_DIR = '/var/log'
ERROR_WILDCARD = '*.error.log'
LOG_LOC = f'{LOG_DIR}/{ERROR_WILDCARD}'
ELOG_KEY = f'{ERROR} {LOG}'

api = Namespace(INFRA_DATA, 'Getting data about our infrastructure.')


@api.route(f'/{SERVERS}/{MAP}')
class ServerMap(Resource):
    """
    Get a map of our servers.
    """
    def get(self):
        servers = srv.get_servers_map()
        return {SERVERS_KEY: servers}


@api.route(f'/{SERVERS}/{LOG}/{ERROR}')
class ErrorLog(Resource):
    """
    Get a map of our servers.
    """
    def get(self):
        result = subprocess.run(f'tail {LOG_LOC}', shell=True,
                                stdout=subprocess.PIPE)
        return {ELOG_KEY: result.stdout.decode('utf-8')}
