from flask_restx import Namespace, Resource

from api_server.consts import (
    BIBLIO, FORM, FIELDS, MAP
)
import bibliography.fields as bibflds

api = Namespace(BIBLIO, 'Stored bibliography.')


BIBLIO_FORM = 'Bibliography Form'


@api.route(f'/{FORM}')
class BibliographyForm(Resource):
    """
    Returns the bibliography form.
    """
    def get(self):
        """
        Returns the bibliography form.
        """
        return {BIBLIO_FORM: {'entry 1': 'temp'}}


BIBLIO_FIELDS = 'Bibliography Fields'


@api.route(f'/{FIELDS}')
class BibliographyFields(Resource):
    """
    Returns the bibliography fields.
    """
    def get(self):
        """
        Returns the bibliography fields.
        """
        return {BIBLIO_FIELDS: bibflds.get_flds()}


BIBLIO_MAP = 'Bibliography Map'


@api.route(f'/{MAP}')
class BibliographyMap(Resource):
    """
    Returns all bibliography entries in a dictionary
    """
    def get(self):
        """
        Returns all bibliography entries in a dictionary
        """
        return {BIBLIO_MAP: {'entry 1': 'temp'}}
