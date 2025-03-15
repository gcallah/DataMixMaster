"""
Report endpoints.
"""
from http import HTTPStatus
import random
import requests

from flask import request, Response, make_response

from flask_restx import Namespace, Resource, fields

import werkzeug.exceptions as wz

from backendcore.emailer.user_email import normalize_email
import backendcore.security.auth_key as ak

import backendcore.api.common as acmn
from backendcore.api.common import get_auth_key_from_request

import data.data_fmts as dfmt
import data.freq as frq
import data.queries as qrys
import data.rpt_query as rqry
import data.rpt_dest as rd

import datasource.missing_data as md

import report.create_report as crpt
import report.rpt as rpt
import report.rpt_form as rform
from report.rpt_form import (
    API_IDS,
    FMT,
    FREQ,
    MISSING_DATA,
    TITLE,
)

from api_server.consts import (
    CREATE,
    CSV_REP,
    DELETE,
    FORM,
    LIST,
    MESSAGE,
    REPORT,
    RETRIEVE,
    SAVE,
    USER,
)

AUTH_USERS = 'auth_users'
IS_VALID_ED = 'is_valid_ed'
RPT_ID = 'rpt_id'
RPT_DESTS = 'rpt_dests'
RPT_DEST_STR = 'Report destinations'
RPT_LIST_STR = 'Reports'

api = Namespace(REPORT, 'Endpoints about generating a report.')
parser = api.parser()
parser.add_argument(ak.AUTH, location='headers')


@api.route(f'/{LIST}/<user_id>')
@api.expect(parser)
class ListReports(Resource):
    def get(self, user_id):
        """
        Retrieves all reports for `user_id`.
        Note: Email normalization is used because user_id is email currently
        """
        auth_key = get_auth_key_from_request(request)
        if not ak.is_valid_key(user_id, auth_key):
            raise wz.Unauthorized(f'Invalid login key: {auth_key=}')
        reports = rqry.fetch_rpts_by_user(normalize_email(user_id))
        return {RPT_LIST_STR: reports}


FILE_NM_LEN = 8
CHOICES = [
    'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K'
]


def gen_file_nm():
    file_nm = ''
    for i in range(0, FILE_NM_LEN):
        j = random.randint(0, len(CHOICES) - 1)
        file_nm += CHOICES[j]
    return file_nm


def csv_resp(resp, ds) -> Response:
    resp.mimetype = CSV_REP
    resp.headers['Content-Disposition'] = \
        f'attachment; filename={gen_file_nm()}.csv'
    return resp


def html_resp(resp, ds) -> Response:
    resp.mimetype = 'text/html'
    return resp


def json_resp(resp, ds) -> Response:
    resp.mimetype = 'application/json'
    return resp


RESPONSES = {
    rpt.JSON: json_resp,
    rpt.CSV: csv_resp,
    rpt.HTML: html_resp,
    rpt.PTML: html_resp,
}


def process_dsrc_arg(args):
    dsrc_str = args.get(API_IDS, None)
    if not dsrc_str:
        raise wz.BadRequest('Must pass at least one data source ID.')
    return dsrc_str.split(',')


def validate_input(args: dict):
    dsrc_ids = process_dsrc_arg(args)
    title = args.get(TITLE, 'Report')
    missing_data = args.get(MISSING_DATA, md.get_default())
    if not md.is_valid(missing_data):
        raise wz.BadRequest(f'Invalid missing data handler: {missing_data}.')
    data_fmt = args.get(FMT, dfmt.get_default())
    if not dfmt.is_valid(data_fmt):
        raise wz.BadRequest(f'Invalid data format: {data_fmt}.')
    freq = args.get(FREQ, frq.get_default())
    if not frq.is_valid(freq):
        raise wz.BadRequest(f'Invalid frequency: {freq}.')
    return (dsrc_ids, title, missing_data, data_fmt, freq)


@api.route(f'/{CREATE}')
class CreateReport(Resource):
    """
    Create a report.
    """
    @api.doc(params=rform.get_form_descr())
    def get(self):
        """
        Create a report.
        """
        try:
            args = acmn.get_args_from_req(request)
            qrys.add_query(args)
            (dsrc_ids, title, mdata, data_fmt, freq) = validate_input(args)
            rpt = crpt.create_report(dsrc_ids,
                                     title,
                                     mdata,
                                     data_fmt,
                                     freq,
                                     args)
            resp = make_response(rpt)
            return RESPONSES[data_fmt](resp, rpt)
        except Exception as e:  # probably external API down or somefin'
            raise wz.NotAcceptable('This data is '
                                   + 'temporarily unavailable: '
                                   + str(e))


@api.route(f'/{DELETE}/<rpt_id>')
class DeleteReport(Resource):
    """
    Delete a report.
    """
    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.NOT_FOUND.value, 'Report not found')
    def delete(self, rpt_id):
        """
        Delete a previously saved api.
        """
        try:
            rqry.del_rpt(rpt_id)
            return {MESSAGE: 'Report successfully deleted'}
        except ValueError:
            raise wz.NotFound(f'Report ID not found: {rpt_id}')


rpt_sections_fields = api.model('Report sections', {
    rqry.NAME: fields.String,
    rqry.TEXT: fields.String,
    rqry.ENABLED: fields.Boolean
})

user_col_flds = api.model('User columns', {
    rqry.COL_NAME: fields.String,
    rqry.COL_FORMULA: fields.String
})

save_rpt_fields = api.model('Save report', {
    # description doesn't seem to get used in Swagger!
    rqry.QRY_PARAMS: fields.String(description='Like param1=val1&param2=val2'),
    rqry.USER: fields.String,
    rqry.SECTIONS: fields.List(fields.Nested(rpt_sections_fields)),
    rqry.EXPIRE_DATE: fields.String(description='YYYY/MM/DD'),
    rqry.RPT_TEXT: fields.String,
    rqry.RPT_TITLE: fields.String,
    rqry.RPT_DEST: fields.String,
    rqry.USER_COLS: fields.List(fields.Nested(user_col_flds)),
})


@api.route(f'/{SAVE}')
@api.expect(parser)
class SaveReport(Resource):
    """
    Save a report.
    """
    @api.expect(save_rpt_fields)
    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.NOT_ACCEPTABLE.value, 'Not acceptable')
    def post(self):
        """
        Save a report for later viewing.
        """
        params = request.json  # just to reduce clutter!
        user = params[rqry.USER]
        auth_key = get_auth_key_from_request(request)
        if not ak.is_valid_key(user, auth_key):
            raise wz.Unauthorized(f'Invalid login key: {auth_key=}')
        try:
            return rqry.create_rpt(
                params[rqry.QRY_PARAMS], user,
                params[rqry.SECTIONS], params[rqry.RPT_TITLE],
                user_cols=params.get(rqry.USER_COLS, None),
                exp_date=params.get(rqry.EXPIRE_DATE, None),
                rpt_text=params.get(rqry.RPT_TEXT, ''),
                rpt_dest=params.get(rqry.RPT_DEST, ''))
        except ValueError as err:
            raise wz.NotAcceptable(f'Save report error: {err=}')


RPT_DATA = 'rpt_data'


@api.route(f'/{RETRIEVE}/<rpt_key>')
class RetrieveReport(Resource):
    """
    Retrieve a report.
    """
    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.NOT_FOUND.value, 'Not Found')
    @api.response(HTTPStatus.BAD_REQUEST.value, 'Bad Request')
    def get(self, rpt_key):
        """
        Retrieve a report.
        """
        rpt_key = requests.utils.unquote(rpt_key)
        rpt_specs = rqry.fetch_rpt(rpt_key)
        if rpt_specs is None:
            raise wz.NotFound(f'Report ID {rpt_key} not found.')
        try:
            args = acmn.get_args_from_str(rpt_specs[rqry.QRY_PARAMS])
        except ValueError as e:
            raise wz.BadRequest(str(e))
        (dsrc_ids, title, mdata, data_fmt, freq) = validate_input(args)
        dset = crpt.fetch_data(dsrc_ids, title, mdata, freq, args)
        ret_data = dset.to_json()
        ret = {rqry.RPT_TITLE: rpt_specs.get(rqry.RPT_TITLE, ''),
               rqry.RPT_TEXT: rpt_specs.get(rqry.RPT_TEXT, ''),
               rqry.SECTIONS: rpt_specs.get(rqry.SECTIONS),
               rqry.USER_COLS: rpt_specs.get(rqry.USER_COLS),
               RPT_DATA: ret_data, }
        return ret


@api.route(f'/{IS_VALID_ED}')
class IsValidEditor(Resource):
    """
    Can user edit rpt_id?
    """
    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.FORBIDDEN.value, 'Forbidden')
    @api.doc(params={RPT_ID: 'Report ID',
                     USER: 'User ID'})
    def get(self):
        args = acmn.get_args_from_req(request)
        if not rqry.is_valid_editor(args[RPT_ID], args[USER]):
            raise wz.Forbidden(f'{args[USER]} cannot edit this api.')
        return 'Valid editor'


@api.route(f'/{RPT_DESTS}/{LIST}')
class ListRptDests(Resource):
    """
    List possible report destinations.
    """
    @api.response(HTTPStatus.OK, 'Success')
    def get(self):
        """
        List possible report destinations.
        """
        dests = rd.fetch_rpt_dests()
        return {RPT_DEST_STR: dests}


@api.route(f'/{RPT_DESTS}/{AUTH_USERS}/{LIST}')
class ListRptDestsWAuths(Resource):
    """
    List possible report destinations with authorized users.
    """
    @api.response(HTTPStatus.OK, 'Success')
    def get(self):
        """
        List possible report destinations with authorized users.
        """
        dests = rd.fetch_rpt_dests_w_auth()
        return {RPT_DEST_STR: dests}


RPT_FORM = 'Report form'


@api.route(f'/{FORM}')
class ReportForm(Resource):
    """
    Get a description of the form to fill out to generate a report.
    """
    def get(self):
        """
        Get the form needed to generate a report.
        """
        return {RPT_FORM: rform.get_form()}
