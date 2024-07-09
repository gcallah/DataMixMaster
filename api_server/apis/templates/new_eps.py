"""
This is a phony endpoint module that serves as a template
for similar modules we want to create.
"""
# Real imports!
from http import HTTPStatus

from flask import request

from flask_restx import fields, Namespace, Resource

import werkzeug.exceptions as wz

from api_server.consts import (
    CODE,
    CREATE,
    DELETE,
    EDIT,
    FIELDS,
    FORM,
    MAP,
    MESSAGE,
    PASS_PHRASE,
    RETRIEVE,
)

# import common.api_common as acmn

# import security.sec_manager as sm

# Fake imports! You have to fill these in with your actual
# fields / form / query modules.
# But they ought to work as is!
import templates.fields as tflds
import templates.form as tform
import templates.query as tqry

TEMPLATE = 'Template'

api = Namespace(TEMPLATE, 'A template for how to set up a basic namespace.')
parser = api.parser()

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


TEMPLATE_ADD_FLDS = api.model('AddNewTemplateEntry', {
    CODE: fields.String,
})


TEMPLATE_ADD_FORM = 'Template Add Form'


@api.route(f'/{CREATE}/{FORM}')
class TemplateAddForm(Resource):
    """
    Form to add a new entry to the glossary.
    """
    def get(self):
        return {TEMPLATE_ADD_FORM: tform.get_form()}


@api.route(f'/{CREATE}')
@api.expect(parser)
class TemplateAdd(Resource):
    """
    Add an entry to the glossary: template always returns Forbidden.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_ACCEPTABLE, 'Not acceptable')
    @api.expect(TEMPLATE_ADD_FLDS)
    def put(self):
        """
        Add a glossary entry.
        """
        jdata = request.json
        pass_phrase = jdata.pop(PASS_PHRASE, None)
        # auth_key = acmn.get_auth_key_from_request(request)
        # if not sm.is_valid_auth_key(sm.TEMPLATE, sm.CREATE, auth_key):
        if True:  # Always create auth error in template.
            raise wz.Forbidden('Invalid auth-key.')
        try:
            gqry.add(jdata, pass_phrase)
        except Exception as err:
            raise wz.NotAcceptable(f'Template entry initialization error: '
                                   f'{err=}')
        return {MESSAGE: 'Template entry added!'}


DEL_TEMPLATE_FLDS = api.model('DeleteTemplateEntry', {
    PASS_PHRASE: fields.String,
})


@api.route(f'/{DELETE}/<code>')
@api.expect(parser)
class TemplateDelete(Resource):
    """
    Deletes an existing entry in the template
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Entry not found')
    @api.response(HTTPStatus.NOT_ACCEPTABLE, 'Not acceptable')
    @api.expect(DEL_TEMPLATE_FLDS)
    def delete(self, code):
        jdata = request.json
        pass_phrase = jdata.pop(PASS_PHRASE, None)
        # auth_key = acmn.get_auth_key_from_request(request)
        # if not sm.is_valid_auth_key(sm.TEMPLATE, sm.DELETE, auth_key):
        if False:
            raise wz.Forbidden('Invalid auth-key.')
        try:
            tqry.delete(code, pass_phrase)
            return {MESSAGE: 'Template entry deleted!'}
        except ValueError:
            raise wz.NotFound(f'Term not found: {code}')


@api.route(f'/{RETRIEVE}/<code>')
class TemplateRetrieve(Resource):
    """
    Get a single template entry.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Data not found')
    def get(self, code):
        entry = tqry.fetch_by_key(code)
        if entry:
            return entry
        else:
            raise wz.NotFound(f'No template entry with {code=}')


EDIT_TEMPLATE_FLDS = api.model('EditTemplateEntry', {
    CODE: fields.String,
})


@api.route(f'/{EDIT}/<code>')
@api.expect(parser)
class TemplateEdit(Resource):
    """
    Edit a single template entry.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Entry not found')
    @api.response(HTTPStatus.NOT_ACCEPTABLE, 'Not acceptable')
    @api.expect(EDIT_TEMPLATE_FLDS)
    def put(self, code):
        jdata = request.json
        pass_phrase = jdata.pop(PASS_PHRASE, None)
        print(f'{pass_phrase=}')
        # auth_key = acmn.get_auth_key_from_request(request)
        # if not sm.is_valid_auth_key(sm.TEMPLATE, sm.UPDATE, auth_key):
        if False:
            # Put the line two above back if you need security.
            raise wz.Forbidden('Invalid auth-key.')
        try:
            if not tqry.update(code, jdata, pass_phrase):
                raise wz.NotFound(f'{code=} not found for updating')
        except ValueError as e:
            raise wz.NotAcceptable(f'Error updating code: {e}')
        return {MESSAGE: 'Template entry updated.'}
