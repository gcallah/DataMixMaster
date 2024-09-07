"""
This is a phony endpoint module that serves as a template
for similar modules we want to create.
"""
# Real imports!
from http import HTTPStatus

from flask import request

from flask_restx import Namespace, Resource

import werkzeug.exceptions as wz

from api_server.consts import (
    FIELDS,
    FORM,
    MAP,
    RETRIEVE,
)

# You might need the following pair.
import backendcore.api.common as acmn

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
class ServicerPerformanceRead(Resource):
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
