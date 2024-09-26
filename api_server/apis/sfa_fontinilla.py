"""
This is a phony endpoint module that serves as a template
for similar modules we want to create.
"""
# Real imports!
from http import HTTPStatus

from flask import request

from flask_restx import Namespace, Resource

import backendcore.api.common as acmn

from api_server.consts import (
    FIELDS,
    FORM,
    MAP,
)

import sfa.fontinilla.fields as flds
import sfa.fontinilla.form as form
import sfa.fontinilla.query as qry

CRT_INDICES = 'CRTxIndices'
TIME_SERIES = 'TimeSeries'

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
    @api.doc(params=form.get_form_descr())
    def get(self):
        """
        Returns CrtIndices data.
        Right now the possible parameter is ignored.
        """
        args = acmn.get_args_from_req(request)
        index = args.get(flds.INDEX, None)
        if index:
            indices = qry.fetch_by_index(index)
        else:
            indices = qry.fetch_dict()
        return {CRT_INDICES: indices}


@api.route(f'/{TIME_SERIES}/<index>/<field>')
class CrtIndicesTimeSeries(Resource):
    """
    Create a time series out of complex CRT table.
    """
    @api.response(HTTPStatus.OK, 'Success')
    def get(self, index, field):
        time_series = qry.fetch_time_series(index, field)
        return {f'{index}: {field}': time_series}
