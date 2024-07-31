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
import common.api_common as acmn
# import security.sec_manager as sm

import sfa.risk_span.gross_issuance.fields as flds
import sfa.risk_span.gross_issuance.form as form
import sfa.risk_span.gross_issuance.query as qry

GROSS_ISSUANCE = 'GrossIssuance'

api = Namespace(GROSS_ISSUANCE, 'Gross Issuance.')
parser = api.parser()

GROSS_ISSUANCE_FIELDS = 'GrossIssuance fields'


@api.route(f'/{FIELDS}')
class GrossIssuanceFields(Resource):
    """
    Get the GrossIssuance fields.
    """
    def get(self):
        """
        Get the GrossIssuance fields.
        """
        return {GROSS_ISSUANCE_FIELDS: flds.get_flds()}


GROSS_ISSUANCE_FORM = 'GrossIssuance query form'


@api.route(f'/{FORM}')
class GrossIssuanceForm(Resource):
    """
    Get the form for querying the GrossIssuance data.
    """
    def get(self):
        """
        Get the form for querying the GrossIssuance data.
        """
        return {GROSS_ISSUANCE_FORM: form.get_form()}


GROSS_ISSUANCES = 'GrossIssuances'


@api.route(f'/{MAP}')
class GrossIssuanceMap(Resource):
    """
    This endpoint serves GrossIssuance data as a dict.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Data not found')
    @api.doc(params=form.get_form_descr())
    def get(self):
        """
        Returns GrossIssuance data.
        Right now the possible parameter is ignored.
        """
        args = acmn.get_args_from_req(request)
        templs = qry.fetch_by_fields(args)
        return {GROSS_ISSUANCES: templs}


GROSS_ISSUANCE_ADD_FLDS = api.model('AddNewGrossIssuanceEntry', {
    CODE: fields.String,
})


GROSS_ISSUANCE_ADD_FORM = 'GrossIssuance Add Form'


@api.route(f'/{CREATE}/{FORM}')
class GrossIssuanceAddForm(Resource):
    """
    Form to add a new entry to the glossary.
    """
    def get(self):
        return {GROSS_ISSUANCE_ADD_FORM: form.get_form()}


@api.route(f'/{CREATE}')
@api.expect(parser)
class GrossIssuanceAdd(Resource):
    """
    Add an entry to the glossary: template always returns Forbidden.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_ACCEPTABLE, 'Not acceptable')
    @api.expect(GROSS_ISSUANCE_ADD_FLDS)
    def put(self):
        """
        Add a glossary entry.
        """
        jdata = request.json
        # auth_key = acmn.get_auth_key_from_request(request)
        # if not sm.is_valid_auth_key(sm.GROSS_ISSUANCE, sm.CREATE, auth_key):
        if True:  # Always create auth error in template.
            raise wz.Forbidden('Invalid auth-key.')
        try:
            qry.add(jdata)
        except Exception as err:
            raise wz.NotAcceptable(f'GrossIssuance entry initialization error:'
                                   f' {err=}')
        return {MESSAGE: 'GrossIssuance entry added!'}


DEL_GROSS_ISSUANCE_FLDS = api.model('DeleteGrossIssuanceEntry', {
    PASS_PHRASE: fields.String,
})


@api.route(f'/{DELETE}/<code>')
@api.expect(parser)
class GrossIssuanceDelete(Resource):
    """
    Deletes an existing entry in the template
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Entry not found')
    @api.response(HTTPStatus.NOT_ACCEPTABLE, 'Not acceptable')
    @api.expect(DEL_GROSS_ISSUANCE_FLDS)
    def delete(self, code):
        # auth_key = acmn.get_auth_key_from_request(request)
        # if not sm.is_valid_auth_key(sm.GROSS_ISSUANCE, sm.DELETE, auth_key):
        if False:
            raise wz.Forbidden('Invalid auth-key.')
        try:
            qry.delete(code)
            return {MESSAGE: 'GrossIssuance entry deleted!'}
        except ValueError:
            raise wz.NotFound(f'Term not found: {code}')


@api.route(f'/{RETRIEVE}/<code>')
class GrossIssuanceRetrieve(Resource):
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


EDIT_GROSS_ISSUANCE_FLDS = api.model('EditGrossIssuanceEntry', {
    CODE: fields.String,
})


@api.route(f'/{EDIT}/<code>')
@api.expect(parser)
class GrossIssuanceEdit(Resource):
    """
    Edit a single template entry.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Entry not found')
    @api.response(HTTPStatus.NOT_ACCEPTABLE, 'Not acceptable')
    @api.expect(EDIT_GROSS_ISSUANCE_FLDS)
    def put(self, code):
        jdata = request.json
        # auth_key = acmn.get_auth_key_from_request(request)
        # if not sm.is_valid_auth_key(sm.GROSS_ISSUANCE, sm.UPDATE, auth_key):
        if False:
            # Put the line two above back if you need security.
            raise wz.Forbidden('Invalid auth-key.')
        try:
            if not qry.update(code, jdata):
                raise wz.NotFound(f'{code=} not found for updating')
        except ValueError as e:
            raise wz.NotAcceptable(f'Error updating code: {e}')
        return {MESSAGE: 'GrossIssuance entry updated.'}
