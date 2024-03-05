from flask_restx import Namespace, Resource

from api_server.consts import (GLOSSARY, LIST)
import glossary.query as gqry

api = Namespace(GLOSSARY, 'Definitions for terms, abrreviations and acronyms.')

GLOSSARY_LIST = 'Glossary List'


@api.route(f'/{GLOSSARY}/{LIST}')
class ListEntries(Resource):
    """
    Returns all glossary entries in a list
    """
    def get(self):
        return gqry.fetch_list()
