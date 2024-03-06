from flask_restx import Namespace, Resource

from api_server.consts import (GLOSSARY, MAP)
import glossary.query as gqry

api = Namespace(GLOSSARY, 'Definitions for terms, abrreviations and acronyms.')

GLOSSARY_MAP = 'Glossary Map'


@api.route(f'/{MAP}')
class GlossaryMap(Resource):
    """
    Returns all glossary entries in a list
    """
    def get(self):
        return {GLOSSARY_MAP: gqry.fetch_dict()}
