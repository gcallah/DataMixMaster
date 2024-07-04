"""
This is a phony endpoint module that serves as a template
for similar modules we want to create.
"""
# Real imports!
from http import HTTPStatus

from flask_restx import Namespace, Resource

from api_server.consts import (
    FIELDS,
    FORM,
    MAP,
)

# Fake imports! You have to fill these in with your actual
# fields / form / query modules.
# But they ought to work as is!
import templates.fields as tflds
import templates.form as tform
import templates.query as tqry

TEMPLATE = 'Template'

api = Namespace(TEMPLATE, 'A template for how to set up a basic namespace.')

TEMPLATE_FIELDS = 'Template fields'


@api.route(f'/{FIELDS}')
class TemplateFields(Resource):
    """
    Get the Template fields.
    """
    def get(self):
        """
        Get the Template fields.
        """
        return {TEMPLATE_FIELDS: tflds.get_flds()}


TEMPLATE_FORM = 'Template query form'


@api.route(f'/{FORM}')
class TemplateForm(Resource):
    """
    Get the form for querying the Template data.
    """
    def get(self):
        """
        Get the form for querying the Template data.
        """
        return {TEMPLATE_FORM: tform.get_form()}


TEMPLATES = 'Templates'


@api.route(f'/{MAP}')
class TemplateMap(Resource):
    """
    This endpoint serves Template data as a dict.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Data not found')
    @api.doc(params=tform.get_form_descr())
    def get(self):
        """
        Returns Template data.
        Right now the possible parameter is ignored.
        """
        templs = tqry.fetch_dict()
        return {TEMPLATES: templs}
