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

# You might need the following pair.
# import backendcore.api.common as acmn
# import backendcore.security.sec_manager as sm

import sfa.fontinilla.fields as flds
import sfa.fontinilla.form as form
import sfa.fontinilla.query as qry

CRT_INDICES = 'CRTxIndices'

api = Namespace(CRT_INDICES, 'Mark Fontinilla & Co. indexes.')
parser = api.parser()

CRT_INDICES_FIELDS = 'CrtIndices fields'


@api.route(f'/{FIELDS}')
class CrtIndicesFields(Resource):
    """
    Get the CrtIndices fields.
    """
    def get(self):
        """
        Get the CrtIndices fields.
        """
        return {CRT_INDICES_FIELDS: flds.get_flds()}


CRT_INDICES_FORM = 'CrtIndices query form'


@api.route(f'/{FORM}')
class CrtIndicesForm(Resource):
    """
    Get the form for querying the CrtIndices data.
    """
    def get(self):
        """
        Get the form for querying the CrtIndices data.
        """
        return {CRT_INDICES_FORM: form.get_form()}


@api.route(f'/{MAP}')
class CrtIndicesMap(Resource):
    """
    This endpoint serves CrtIndices data as a dict.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Data not found')
    @api.doc(params=form.get_form_descr())
    def get(self):
        """
        Returns CrtIndices data.
        Right now the possible parameter is ignored.
        """
        templs = qry.fetch_dict()
        return {CRT_INDICES: templs}


CRT_INDICES_ADD_FLDS = api.model('AddNewCrtIndicesEntry', {
    CODE: fields.String,
})


CRT_INDICES_ADD_FORM = 'CrtIndices Add Form'


@api.route(f'/{CREATE}/{FORM}')
class CrtIndicesAddForm(Resource):
    """
    Form to add a new entry to the glossary.
    """
    def get(self):
        return {CRT_INDICES_ADD_FORM: form.get_form()}


@api.route(f'/{CREATE}')
@api.expect(parser)
class CrtIndicesAdd(Resource):
    """
    Add an entry to the glossary: template always returns Forbidden.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_ACCEPTABLE, 'Not acceptable')
    @api.expect(CRT_INDICES_ADD_FLDS)
    def put(self):
        """
        Add a glossary entry.
        """
        jdata = request.json
        pass_phrase = jdata.pop(PASS_PHRASE, None)
        # auth_key = acmn.get_auth_key_from_request(request)
        # if not sm.is_valid_auth_key(sm.CRT_INDICES, sm.CREATE, auth_key):
        if True:  # Always create auth error in template.
            raise wz.Forbidden('Invalid auth-key.')
        try:
            qry.add(jdata, pass_phrase)
        except Exception as err:
            raise wz.NotAcceptable(f'CrtIndices entry initialization error: '
                                   f'{err=}')
        return {MESSAGE: 'CrtIndices entry added!'}


DEL_CRT_INDICES_FLDS = api.model('DeleteCrtIndicesEntry', {
    PASS_PHRASE: fields.String,
})


@api.route(f'/{DELETE}/<code>')
@api.expect(parser)
class CrtIndicesDelete(Resource):
    """
    Deletes an existing entry in the template
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Entry not found')
    @api.response(HTTPStatus.NOT_ACCEPTABLE, 'Not acceptable')
    @api.expect(DEL_CRT_INDICES_FLDS)
    def delete(self, code):
        jdata = request.json
        pass_phrase = jdata.pop(PASS_PHRASE, None)
        # auth_key = acmn.get_auth_key_from_request(request)
        # if not sm.is_valid_auth_key(sm.CRT_INDICES, sm.DELETE, auth_key):
        if False:
            raise wz.Forbidden('Invalid auth-key.')
        try:
            qry.delete(code, pass_phrase)
            return {MESSAGE: 'CrtIndices entry deleted!'}
        except ValueError:
            raise wz.NotFound(f'Term not found: {code}')


@api.route(f'/{RETRIEVE}/<code>')
class CrtIndicesRetrieve(Resource):
    """
    Get a single template entry.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Data not found')
    def get(self, code):
        entry = qry.fetch_by_key(code)
        if entry:
            return entry
        else:
            raise wz.NotFound(f'No template entry with {code=}')


EDIT_CRT_INDICES_FLDS = api.model('EditCrtIndicesEntry', {
    CODE: fields.String,
})


@api.route(f'/{EDIT}/<code>')
@api.expect(parser)
class CrtIndicesEdit(Resource):
    """
    Edit a single template entry.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Entry not found')
    @api.response(HTTPStatus.NOT_ACCEPTABLE, 'Not acceptable')
    @api.expect(EDIT_CRT_INDICES_FLDS)
    def put(self, code):
        jdata = request.json
        pass_phrase = jdata.pop(PASS_PHRASE, None)
        print(f'{pass_phrase=}')
        # auth_key = acmn.get_auth_key_from_request(request)
        # if not sm.is_valid_auth_key(sm.CRT_INDICES, sm.UPDATE, auth_key):
        if False:
            # Put the line two above back if you need security.
            raise wz.Forbidden('Invalid auth-key.')
        try:
            if not qry.update(code, jdata, pass_phrase):
                raise wz.NotFound(f'{code=} not found for updating')
        except ValueError as e:
            raise wz.NotAcceptable(f'Error updating code: {e}')
        return {MESSAGE: 'CrtIndices entry updated.'}
