"""
Endpoints describing our infrastructure.
"""
from flask_restx import Namespace, Resource

import data.servers as srv

from api_server.consts import (
    INFRA_DATA,
    MAP,
    SERVERS,
    SERVERS_KEY,
)

api = Namespace(INFRA_DATA, 'Getting data about our infrastructure.')


@api.route(f'/{SERVERS}/{MAP}')
class ServerMap(Resource):
    """
    Get a map of our servers.
    """
    def get(self):
        servers = srv.get_servers_map()
        return {SERVERS_KEY: servers}
