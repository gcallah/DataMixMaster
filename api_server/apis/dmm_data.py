"""
Miscellaneous data that we serve ourselves.
"""
from http import HTTPStatus

from flask import request, make_response

from flask_restx import Namespace, Resource

import werkzeug.exceptions as wz

import backendcore.api.common as acmn

from common.constants import FREQ

import data.data_fmts as dfmt
import data.freq as frq
import data.time_series as ts

import datasource.sources.test_source as tsrc

import geo_data.ami_fields as amiflds
import geo_data.ami_form as amiform
import geo_data.ami_query as amiqry

from api_server.consts import (
    AMI,
    AMI_FIELDS,
    AMIS,
    CONT_TYPE,
    CSV_REP,
    DMM_DATA,
    FIELDS,
    FORM,
    LIST,
    MAP,
)

from api_server.utils import split_list

api = Namespace(DMM_DATA, 'Miscellaneous data we store ourselves.')


@api.route('/<name>')
class DMMData(Resource):
    """
    Fetch data from our own DB.
    """
    from api_server.apis.__init__ import get_api_obj

    @get_api_obj().representation(CSV_REP)
    def get(self, name):
        """
        Fetches data from our own DB.
        """
        data = ts.fetch_time_series(name, fmt=dfmt.CSV)
        if data is None:
            raise wz.NotFound(f'Time series {name=} not found')
        resp = make_response(data)
        resp.headers[CONT_TYPE] = CSV_REP
        return resp


@api.route(f'/{AMI}/{FIELDS}')
class AmiFields(Resource):
    """
    Get the AMI fields.
    """
    def get(self):
        """
        Get the AMI fields.
        """
        fields = amiflds.get_flds()
        return {AMI_FIELDS: fields}


AMI_FORM = 'AMI form'


@api.route(f'/{AMI}/{FORM}')
class AmiForm(Resource):
    """
    Get the form for querying the AMI data.
    """
    def get(self):
        """
        Get the form for querying the AMI data.
        """
        form = amiform.get_form()
        return {AMI_FORM: form}


def get_ami_params():
    params = amiform.get_form_descr()
    return params | {amiqry.FIPS: 'FIPS county code'}


def get_ami_args(request):
    args = acmn.get_args_from_req(request)
    split_list(args, amiqry.STATE)
    split_list(args, amiqry.YEAR)
    split_list(args, amiqry.FIPS)
    return args


@api.route(f'/{AMI}/{LIST}')
class AmiList(Resource):
    """
    This endpoint lists AMI data.
    """
    params = get_ami_params()

    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Data not found')
    @api.doc(params=params)
    def get(self):
        """
        Returns AMI data.
        """
        args = get_ami_args(request)
        try:
            amis = amiqry.fetch_list(params=args)
            if amis is None:
                raise wz.NotFound(f'No data for: {args}')
        except ValueError as e:
            raise wz.BadRequest(f'Bad param: {str(e)}')
        return {AMIS: amis}


@api.route(f'/{AMI}/{MAP}')
class AmiMap(Resource):
    """
    This endpoint returns AMI data as a dict.
    """
    params = get_ami_params()

    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Data not found')
    @api.doc(params=params)
    def get(self):
        """
        Returns AMI data.
        """
        args = get_ami_args(request)
        try:
            amis = amiqry.fetch_dict(params=args)
            if amis is None:
                raise wz.NotFound(f'No data for: {args}')
        except ValueError as e:
            raise wz.BadRequest(f'Bad param: {str(e)}')
        return {AMIS: amis}


TEST = 'TestData'


@api.route(f'/{TEST}/<{FREQ}>')
class TestData(Resource):
    """
    Returns a test dataset with the given frequency
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Data not found')
    def get(self, freq):
        print(freq)
        return {TEST: tsrc.get_data(FREQ)}
