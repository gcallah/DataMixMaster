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

CRT_INDICES_FIELDS = 'CRTIndices fields'


@api.route(f'/{FIELDS}')
class CRTIndicesFields(Resource):
    """
    Get the CRTIndices fields.
    """
    def get(self):
        """
        Get the CRTIndices fields.
        """
        return {CRT_INDICES_FIELDS: flds.get_flds()}


CRT_INDICES_FORM = 'CRTIndices query form'


@api.route(f'/{FORM}')
class CRTIndicesForm(Resource):
    """
    Get the form for querying the CRTIndices data.
    """
    def get(self):
        """
        Get the form for querying the CRTIndices data.
        """
        return {CRT_INDICES_FORM: form.get_form()}


CRT_TIME_SERIES_FORM = 'CRTIndices time series form'


@api.route(f'/{TIME_SERIES}/{FORM}')
class CRTTimeSeriesForm(Resource):
    """
    Get the form for querying the CRTIndices data.
    """
    def get(self):
        """
        Get the form for querying the CRTIndices data.
        """
        return {CRT_TIME_SERIES_FORM: form.get_time_series_form()}


@api.route(f'/{MAP}')
class CRTIndicesMap(Resource):
    """
    This endpoint serves CRTIndices data as a dict.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.doc(params=form.get_form_descr())
    def get(self):
        """
        Returns CRTIndices data.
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
class CRTIndicesTimeSeries(Resource):
    """
    Create a time series out of complex CRT table.
    """
    @api.response(HTTPStatus.OK, 'Success')
    def get(self, index, field):
        time_series = qry.fetch_time_series(index, field)
        return {f'{index}: {field}': time_series}
