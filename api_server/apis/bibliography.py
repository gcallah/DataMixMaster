from flask_restx import Namespace, Resource

from api_server.consts import (BIBLIO, MAP)

api = Namespace(BIBLIO, 'Stored bibliography.')

BIBLIO_MAP = 'Bibliography Map'


@api.route(f'/{MAP}')
class BibliographyMap(Resource):
    """
    Returns all bibliography entries in a dictionary
    """
    def get(self):
        return {BIBLIO_MAP: {'entry 1': 'temp'}}
