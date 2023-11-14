"""
HMDA endpoints.
"""
from http import HTTPStatus

from flask import request

from flask_restx import Namespace, Resource

import werkzeug.exceptions as wz

import common.api_common as acmn

import geo_data.geo_entities as gent

from geo_data.region_consts import (REGION)
import hmda.flds_interface as fldsi
import hmda.state_query as sq
import hmda.state_query_form as sqf
import hmda.aggr_query as aq
import hmda.aggr_form as aqf
import hmda.aggr_flds as aqflds
import hmda.utils.aggr_util_flds as agflds

from api_server.consts import (
    ACCESS_TOKEN,
    AGGR,
    FIELDS,
    FORM,
    HMDA_ACCESS_TOKEN,
    HMDA_DATA,
    LIST,
    MAP,
    REQ_ORIGIN,
    STATE,
)
from api_server.utils import split_list

api = Namespace(HMDA_DATA, 'Fetching our geographical data.')

HMDA_AGGR_FORM = 'HMDA aggregate form'
HMDA_AGGR_FLDS = 'HMDA aggregate fields'


def access_control(args):
    tok = args.get(ACCESS_TOKEN, None)
    if not tok or tok != HMDA_ACCESS_TOKEN:
        raise wz.Forbidden('Access denied')
    else:
        del args[ACCESS_TOKEN]
    return args


def add_access_token(params: dict) -> dict:
    params[ACCESS_TOKEN] = 'Access token'
    return params


@api.route(f'/{AGGR}/{FORM}')
class HMDAAggrForm(Resource):
    """
    Get the form for querying the HMDA aggregate data.
    """
    def get(self):
        """
        Get the form for querying the HMDA aggregate data.
        """
        form = aqf.get_form()
        return {HMDA_AGGR_FORM: form}


@api.route(f'/{AGGR}/{FIELDS}')
class HMDAAggrFields(Resource):
    """
    Get the fields for querying the HMDA aggregate data.
    """
    def get(self):
        """
        Get the form for querying the HMDA aggregate data.
        """
        fields = aqflds.get_flds()
        return {HMDA_AGGR_FLDS: fields}


MORT_AGGRS = 'Mortgage Aggregates'


@api.route(f'/{AGGR}/{LIST}')
class HMDAAggrList(Resource):
    """
    This endpoint returns mortgage aggregates for some fields,
    for some regions.
    """
    params = aqf.get_form_descr()
    params = add_access_token(params)

    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'State not found')
    @api.doc(params=params)
    def get(self):
        """
        Returns aggregate loan data as a list.
        """
        args = acmn.get_args_from_req(request)
        split_list(args, aqf.FIELDS)
        split_list(args, aqf.STATES)
        args = access_control(args)
        aggrs = aq.fetch_aggrs(args.get(aqf.FIELDS, []),
                               nation=args.get(aqf.NATIONAL, False),
                               region=args.get(aqf.REGIONAL, False),
                               division=args.get(aqf.DIVISIONAL, False),
                               states=args.get(aqf.STATES, []))

        if aggrs is None:
            raise wz.NotFound('No data for this query.')
        return {MORT_AGGRS: aggrs}


@api.route(f'/{AGGR}/{MAP}')
class HMDAAggrMap(Resource):
    """
    This endpoint returns mortgage aggregates for some fields,
    for some regions, formatted in a list of dictionaries.
    """
    params = aqf.get_form_descr()
    params = add_access_token(params)

    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'State not found')
    @api.doc(params=params)
    def get(self):
        """
        Returns aggregate loan data as a list of dictionaries.
        """
        args = acmn.get_args_from_req(request)
        split_list(args, aqf.FIELDS)
        split_list(args, aqf.STATES)
        split_list(args, aqf.REGIONAL)
        split_list(args, aqf.DIVISIONAL)
        args = access_control(args)
        fields = args.get(aqf.FIELDS, [])
        if not fldsi.is_valid_flds(fields):
            raise wz.BadRequest(f'Bad field param: {fields}')
        aggrs = aq.fetch_aggr_data(flds=fields,
                                   nation=args.get(aqf.NATIONAL, False),
                                   regions=args.get(aqf.REGIONAL, []),
                                   divisions=args.get(aqf.DIVISIONAL, []),
                                   states=args.get(aqf.STATES, []))
        aggrs = aq.update_to_md(aggrs, request.headers.get(REQ_ORIGIN))

        if aggrs is None:
            raise wz.NotFound('No data for this query.')
        return {MORT_AGGRS: aggrs}


HMDA_FIELDS = 'HMDA fields'


@api.route(f'/{FIELDS}')
class HMDAFields(Resource):
    """
    List of HMDA fields with descriptions of values.
    """
    @api.response(HTTPStatus.OK, 'Success')
    def get(self):
        """
        Returns HMDA fields.
        """
        return {HMDA_FIELDS: fldsi.get_raw_flds()}


HMDA_STATE_FORM = 'HMDA state form'


@api.route(f'/{STATE}/{FORM}')
class HMDAStateForm(Resource):
    """
    Get the form for querying the HMDA state-level mortgage data.
    """
    def get(self):
        """
        Get the form for querying the HMDA data.
        """
        form = sqf.get_form()
        return {HMDA_STATE_FORM: form}


MORTGAGES = 'Mortgages'
HMDA_FETCH_LIMIT = 8000


@api.route(f'/{STATE}/{LIST}/<state_code>/<year>')
class HMDAStateList(Resource):
    """
    This endpoint lists mortgages from a state.
    """
    params = sqf.get_form_descr()
    params.update(sqf.get_special_params())
    params = add_access_token(params)

    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Data not found')
    @api.response(HTTPStatus.BAD_REQUEST, 'Parameter not found')
    @api.response(HTTPStatus.FORBIDDEN,
                  'You are not allowed access to this data.')
    @api.doc(params=params)
    def get(self, state_code, year):
        """
        Returns loan data as a list.
        """
        args = acmn.get_args_from_req(request)
        args = access_control(args)
        try:
            loans = sq.fetch_loans(state_code, year,
                                   opt_params=args, limit=HMDA_FETCH_LIMIT)
            if loans is None:
                raise wz.NotFound(f'No data for: {state_code}, {year}')
        except ValueError as e:
            raise wz.BadRequest(f'Bad param: {str(e)}')
        return {MORTGAGES: loans}


@api.route(f'/{AGGR}/<geo_level>/<geo_code>/<aggr_fld>')
class HMDAAvgAggr(Resource):
    """
    This endpoints gets a single average aggregate for a single geo entity.
    """
    params = {}
    params = add_access_token(params)

    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Data not found')
    @api.response(HTTPStatus.BAD_REQUEST, 'Parameter not found')
    @api.response(HTTPStatus.FORBIDDEN,
                  'You are not allowed access to this data.')
    @api.doc(params=params)
    def get(self, geo_level, geo_code, aggr_fld):
        """
        Returns a single average aggregate field from a geo entity
        """
        args = acmn.get_args_from_req(request)
        access_control(args)

        GEO_LEVELS = {
            agflds.CNTRY: [],
            REGION: [],
            agflds.DIVISION: [],
            agflds.STATE: [],
        }
        valid = gent.is_valid_code_for_level(geo_level, geo_code)
        flds = [aggr_fld]
        GEO_LEVELS[geo_level] = [geo_code]
        if valid:
            aggrs = aq.fetch_aggr_data(flds=flds,
                                       nation=bool(GEO_LEVELS[agflds.CNTRY]),
                                       regions=GEO_LEVELS[REGION],
                                       divisions=GEO_LEVELS[agflds.DIVISION],
                                       states=GEO_LEVELS[agflds.STATE])
            if aggrs is None:
                raise wz.NotFound('No data for this query.')
            return {MORT_AGGRS: aggrs[0][aq.AGGR_DATA]}

        else:
            raise wz.BadRequest(f"{geo_code} is not a valid code for "
                                f"{geo_level}")
