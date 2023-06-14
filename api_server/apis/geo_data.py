"""
Geographical endpoints.
"""
from http import HTTPStatus

from flask import request

from flask_restx import Namespace, Resource

import werkzeug.exceptions as wz

import common.api_common as acmn

import datasource.data_repos.country_repo as crepo
import datasource.data_repos.state_repo as srepo

import geo_data.county_fields as cntflds
import geo_data.county_form as cntform
import geo_data.county_query as cntqry

import geo_data.msa_fields as msaflds
import geo_data.msa_form as msaform
import geo_data.msa_query as msaqry

from api_server.consts import (
    FIELDS,
    FORM,
    GEO_DATA,
    MAP,
    MSA,
    RETRIEVE,
    STATES,
    USCNT,
    USCNTS,
)

COUNTRIES = 'Countries'
MSAS = 'MSAs'

api = Namespace(GEO_DATA, 'Fetching our geographical data.')


@api.route(f'/{COUNTRIES}/{MAP}')
class CountryMap(Resource):
    """
    This endpoint lists all countries, mapping
    ISO 3 country codes to country name.
    """
    def get(self):
        """
        Returns our countries as a dictionary.
        """
        return {"Countries": crepo.fetch_countries()}


@api.route(f'/{STATES}/{MAP}')
class StateMap(Resource):
    """
    This endpoint lists all US states.
    """
    def get(self):
        """
        Returns our states as a dictionary.
        """
        return {"States": srepo.fetch_states()}


@api.route(f'/{USCNT}/{RETRIEVE}/<fips>')
class USCountyRetrieve(Resource):
    """
    Get a single US county.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Data not found')
    def get(self, fips):
        county = cntqry.fetch_county_by_fips(fips)
        if county:
            return county
        else:
            raise wz.NotFound(f'No county with {fips=}')


USCNT_FIELDS = 'US County fields'


@api.route(f'/{USCNT}/{FIELDS}')
class USCountyFields(Resource):
    """
    Get the USCNT fields.
    """
    def get(self):
        """
        Get the USCNT fields.
        """
        fields = cntflds.get_flds()
        return {USCNT_FIELDS: fields}


USCNT_FORM = 'US County query form'


@api.route(f'/{USCNT}/{FORM}')
class USCountyForm(Resource):
    """
    Get the form for querying the USCNT data.
    """
    def get(self):
        """
        Get the form for querying the USCNT data.
        """
        form = cntform.get_form()
        return {USCNT_FORM: form}


@api.route(f'/{USCNT}/{MAP}')
class USCountyMap(Resource):
    """
    This endpoint serves US County data as a dict.
    """

    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Data not found')
    @api.doc(params=cntform.get_form_descr())
    def get(self):
        """
        Returns US County data.
        """
        args = acmn.get_args_from_req(request)
        state = args.get(cntqry.STATE, None)
        try:
            amis = cntqry.fetch_counties_as_dict(state)
            if amis is None:
                raise wz.NotFound(f'No data for: {args}')
        except ValueError as e:
            raise wz.BadRequest(f'Bad param: {str(e)}')
        return {USCNTS: amis}


@api.route(f'/{MSA}/{RETRIEVE}/<fips>')
class MSARetrieve(Resource):
    """
    Get a single US county.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Data not found')
    def get(self, fips):
        county = msaqry.fetch_county_by_fips(fips)
        if county:
            return county
        else:
            raise wz.NotFound(f'No county with {fips=}')


MSA_FIELDS = 'MSA fields'


@api.route(f'/{MSA}/{FIELDS}')
class MSAFields(Resource):
    """
    Get the MSA fields.
    """
    def get(self):
        """
        Get the MSA fields.
        """
        fields = msaflds.get_flds()
        return {MSA_FIELDS: fields}


MSA_FORM = 'MSA query form'


@api.route(f'/{MSA}/{FORM}')
class MSAForm(Resource):
    """
    Get the form for querying the MSA data.
    """
    def get(self):
        """
        Get the form for querying the MSA data.
        """
        form = msaform.get_form()
        return {MSA_FORM: form}


@api.route(f'/{MSA}/{MAP}')
class MSAMap(Resource):
    """
    This endpoint serves MSA data as a dict.
    """

    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Data not found')
    @api.doc(params=msaform.get_form_descr())
    def get(self):
        """
        Returns MSA data.
        """
        args = acmn.get_args_from_req(request)
        state = args.get(msaqry.STATES, None)
        try:
            amis = msaqry.fetch_msas_as_dict(state)
            if amis is None:
                raise wz.NotFound(f'No data for: {args}')
        except ValueError as e:
            raise wz.BadRequest(f'Bad param: {str(e)}')
        return {MSAS: amis}
