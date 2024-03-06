"""
Glossary endpoints.
"""
from http import HTTPStatus

from flask_restx import Namespace, Resource

from api_server.consts import (
    FIELDS,
    FORM,
    GLOSSARY,
    MAP
)

import glossary.fields as gflds
import glossary.form as gform
import glossary.query as gqry

api = Namespace(GLOSSARY, 'Definitions for terms, abrreviations and acronyms.')

GLOSSARY_FIELDS = 'Glossary Fields'
GLOSSARY_FORM = 'Glossary Form'
GLOSSARY_MAP = 'Glossary Map'


@api.route(f'/{FIELDS}')
class GlossaryFields(Resource):
    """
    Returns all glossary entries in a list
    """
    def get(self):
        return {GLOSSARY_FIELDS: gflds.get_flds()}


@api.route(f'/{FORM}')
class GlossaryForm(Resource):
    """
    Returns all glossary entries in a list
    """
    def get(self):
        return {GLOSSARY_FORM: gform.get_form()}


@api.route(f'/{MAP}')
class GlossaryMap(Resource):
    """
    Returns all glossary entries in a list
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.doc(params=gform.get_form_descr())
    def get(self):
        return {GLOSSARY_MAP: gqry.fetch_dict()}
