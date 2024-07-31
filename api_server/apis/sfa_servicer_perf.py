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

import sfa.risk_span.servicer_perf.fields as flds
import sfa.risk_span.servicer_perf.form as form
import sfa.risk_span.servicer_perf.query as qry

SERVICER_PERF = 'ServicerPerformance'

api = Namespace(SERVICER_PERF, 'Servicer Performance.')
parser = api.parser()

SERVICER_PERF_FIELDS = 'ServicerPerformance fields'


@api.route(f'/{FIELDS}')
class ServicerPerformanceFields(Resource):
    """
    Get the ServicerPerformance fields.
    """
    def get(self):
        """
        Get the ServicerPerformance fields.
        """
        return {SERVICER_PERF_FIELDS: flds.get_flds()}


SERVICER_PERF_FORM = 'ServicerPerformance query form'


@api.route(f'/{FORM}')
class ServicerPerformanceForm(Resource):
    """
    Get the form for querying the ServicerPerformance data.
    """
    def get(self):
        """
        Get the form for querying the ServicerPerformance data.
        """
        return {SERVICER_PERF_FORM: form.get_form()}


SERVICER_PERFS = 'ServicerPerformances'


@api.route(f'/{MAP}')
class ServicerPerformanceMap(Resource):
    """
    This endpoint serves ServicerPerformance data as a dict.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Data not found')
    @api.doc(params=form.get_form_descr())
    def get(self):
        """
        Returns ServicerPerformance data.
        Right now the possible parameter is ignored.
        """
        args = acmn.get_args_from_req(request)
        templs = qry.fetch_by_fields(args)
        return {SERVICER_PERFS: templs}


SERVICER_PERF_ADD_FLDS = api.model('AddNewServicerPerformanceEntry', {
    CODE: fields.String,
})


SERVICER_PERF_ADD_FORM = 'ServicerPerformance Add Form'


@api.route(f'/{CREATE}/{FORM}')
class ServicerPerformanceAddForm(Resource):
    """
    Form to add a new entry to servicer perf.
    """
    def get(self):
        return {SERVICER_PERF_ADD_FORM: form.get_form()}


@api.route(f'/{CREATE}')
@api.expect(parser)
class ServicerPerformanceAdd(Resource):
    """
    Add an entry to the collection: template always returns Forbidden.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_ACCEPTABLE, 'Not acceptable')
    @api.expect(SERVICER_PERF_ADD_FLDS)
    def put(self):
        """
        Add a glossary entry.
        """
        jdata = request.json
        # auth_key = acmn.get_auth_key_from_request(request)
        # if not sm.is_valid_auth_key(sm.SERVICER_PERF, sm.CREATE, auth_key):
        if True:  # Always create auth error in template.
            raise wz.Forbidden('Invalid auth-key.')
        try:
            qry.add(jdata)
        except Exception as err:
            raise wz.NotAcceptable('ServicerPerformance entry initialization '
                                   f'error: {err=}')
        return {MESSAGE: 'ServicerPerformance entry added!'}


DEL_SERVICER_PERF_FLDS = api.model('DeleteServicerPerformanceEntry', {
    PASS_PHRASE: fields.String,
})


@api.route(f'/{DELETE}/<code>')
@api.expect(parser)
class ServicerPerformanceDelete(Resource):
    """
    Deletes an existing entry in the template
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Entry not found')
    @api.response(HTTPStatus.NOT_ACCEPTABLE, 'Not acceptable')
    @api.expect(DEL_SERVICER_PERF_FLDS)
    def delete(self, code):
        # auth_key = acmn.get_auth_key_from_request(request)
        # if not sm.is_valid_auth_key(sm.SERVICER_PERF, sm.DELETE, auth_key):
        if False:
            raise wz.Forbidden('Invalid auth-key.')
        try:
            qry.delete(code)
            return {MESSAGE: 'ServicerPerformance entry deleted!'}
        except ValueError:
            raise wz.NotFound(f'Term not found: {code}')


@api.route(f'/{RETRIEVE}/<code>')
class ServicerPerformanceRetrieve(Resource):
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


EDIT_SERVICER_PERF_FLDS = api.model('EditServicerPerformanceEntry', {
    CODE: fields.String,
})


@api.route(f'/{EDIT}/<code>')
@api.expect(parser)
class ServicerPerformanceEdit(Resource):
    """
    Edit a single template entry.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Entry not found')
    @api.response(HTTPStatus.NOT_ACCEPTABLE, 'Not acceptable')
    @api.expect(EDIT_SERVICER_PERF_FLDS)
    def put(self, code):
        jdata = request.json
        # auth_key = acmn.get_auth_key_from_request(request)
        # if not sm.is_valid_auth_key(sm.SERVICER_PERF, sm.UPDATE, auth_key):
        if False:
            # Put the line two above back if you need security.
            raise wz.Forbidden('Invalid auth-key.')
        try:
            if not qry.update(code, jdata):
                raise wz.NotFound(f'{code=} not found for updating')
        except ValueError as e:
            raise wz.NotAcceptable(f'Error updating code: {e}')
        return {MESSAGE: 'ServicerPerformance entry updated.'}
