# Copyright 2020 API MixMaster LLC. All rights reserved.
"""
This module contains all of our endpoints, and their documentation.
We are cutting over from using `stype` to using `freq` to name our
frequency variables. This module still uses `stype` where the clients
depend upon that, but has cut over where they don't.
This module naturally will import from lots of places, but I do hope we can cut
back some of these imports!
"""
import os
from http import HTTPStatus
import random

from flask import (
    Flask, request, make_response, redirect, Response
)
from flask_cors import CORS
import flask_restx as frx
from flask_restx import Resource, fields, Namespace
import werkzeug.exceptions as wz
from werkzeug.routing import Rule

import dashboards.sfa as sfa
import dashboards.which_dash as wd
import subscription as sb

import common.api_common as acmn
from common.api_consts import USER
from common.log import log_info

from api_server.consts import (  # noqa F401
    ADD,
    AGGR,
    AMI,
    API_DATA,
    API_IDS,
    API_PRE,
    AUTH_KEY,
    COUNTRIES,
    CSV_REP,
    DATA,
    DATE_RANGE,
    DATE_RANGE_NM,
    DMM_DATA,
    ENDPOINTS,
    FIELDS,
    FORM,
    HMDA_DATA,
    GEO_DATA,
    INFRA_DATA,
    LOGIN,
    MAP,
    LIST,
    REPLACE,
    RETRIEVE,
    SERVERS,
    SERVERS_KEY,
    SIGNUP,
    STATE,
    STYPES,
    USCNT,
    USER_DATA,
)
import api_server.menus as mnu
import api_server.run_query as rq

import data.data_fmts as dfmt
import data.domain as dom
import data.freq as frq
import data.queries as qrys
import data.reports as rpts
import data.rpt_dest as rd

import datasource.primary_key as pk
import datasource.data_source as dsrc
import datasource.ds_adder as adder
import datasource.data_repos.data_repo as repo
import datasource.data_repos.data_source_repo as dsrc_repo
import datasource.missing_data as md

import report.data_set as ds
import report.rpt as rpt
import report.rpt_params as rparam

from api_server.apis import (  # noqa F401
    api,
    signup,
    EMAIL,
    FIRST_NAME,
    LAST_NAME,
    NEW_PW,
    ORG,
    PASSWORD,
    PW_RESET_TOK,
    RECIP_EMAIL,
    RESET_PW,
    RPT_RECIPS,
    SAMPLE_PASSWORD,
    SAMPLE_SIGNUP_FLDS,
    USER_ID,
    VALID_KEY,
)

app = Flask(__name__, static_folder=wd.STATIC_DIR)
app.config['RESTX_ERROR_404_HELP'] = False
app.config['JSON_SORT_KEYS'] = False

PASS_PHRASE = dsrc.PASS_PHRASE

CORS(app)
api.init_app(app)

DEF_PORT = 8000
LOCAL_HOST = '127.0.0.1'

PROJ_DIR = os.getenv('PROJ_DIR', default='')

REQ_API_FLDS = [ds.NAME, ds.DESCR, ds.DTYPE, ds.STYPE, ds.OUR_HDRS,
                ds.API_RESP_HDRS, ds.COLS, ds.DATA]

# Endpoint constants
ENDPOINT_STR = 'Available endpoints'
RPT_DEST_STR = 'Report destinations'
RPT_LIST_STR = 'Reports'

# Fields:
REFRESH = 'refresh'
AUTH_USERS = 'auth_users'
CREATE = 'create'
SAVE = 'save'
DELETE = 'delete'
IS_VALID_ED = 'is_valid_ed'
RPT_ID = 'rpt_id'

# new rule: the slashes (/) should NEVER be in constants
# unless the constant is a cat of two constants and needs the slash
# in between. The existing slashes will be eliminated CAUTIOUSLY.
RPT_DESTS = 'rpt_dests'
APISEARCH = 'search'
CATS = 'Categories'
KEY_TYPES = 'KeyTypes'
DOMAINS = 'Domains'
MDATA_EP = 'MissingData'

HELLO = '/hello'
CHECKOUT_SESSION = f'/checkout_session/{CREATE}'
PAY_PROV_WEBHOOK = '/pay_prov_webhook'
CUSTOMER_PORTAL = f'/customer_portal_session/{CREATE}'
DASHBOARD = 'dashboard'
CREATE_API = f'/{CREATE}'
API_FORM = f'/{FORM}'
FMT = 'fmt'
FMT_DESCR = f'Valid formats: {dfmt.get_valid_fmts()}, default: json'
MESSAGE = 'message'

# Endpoint categories
PAYMENT = 'payment'
API_TYPES = 'api_types'
ADD_API = 'add_api'
REPORT = 'report'
MENUS = 'menus'

payment = Namespace(PAYMENT, 'Payments')
api.add_namespace(payment, path='')
api_types = Namespace(API_TYPES, 'API type info')
api.add_namespace(api_types)
add_api = Namespace(ADD_API, 'Adding APIs')
api.add_namespace(add_api)
endpoints = Namespace(ENDPOINTS, 'Getting data about our endpoints.')
api.add_namespace(endpoints)
report = Namespace(REPORT, 'Specifying and creating a report')
api.add_namespace(report)
menus = Namespace(MENUS, 'Serving various menus')
api.add_namespace(menus)

# Now add the namespace (NS) to the endpoints:
DMM_DATA_W_NS = f'{DMM_DATA}'
SIGNUP_W_NS = f'/{USER_DATA}/{SIGNUP}'
LOGIN_W_NS = f'/{USER_DATA}/{LOGIN}'
PW_RESET_TOK_W_NS = f'/{USER_DATA}/{PW_RESET_TOK}'
RESET_PW_W_NS = f'/{USER_DATA}/{RESET_PW}'
VALID_KEY_W_NS = f'/{USER_DATA}/{VALID_KEY}'
ADD_RECIP_W_NS = f'/{USER_DATA}/{RPT_RECIPS}/{ADD}'
REPLACE_RECIPS_W_NS = f'/{USER_DATA}/{RPT_RECIPS}/{REPLACE}'
LIST_RECIP_W_NS = f'/{USER_DATA}/{RPT_RECIPS}/{LIST}'
CREATE_RPT_W_NS = f'/{REPORT}/{CREATE}'
DELETE_RPT_W_NS = f'/{REPORT}/{DELETE}'
LIST_RPT_W_NS = f'/{REPORT}/{LIST}'
SAVE_RPT_W_NS = f'/{REPORT}/{SAVE}'
RETRIEVE_RPT_W_NS = f'/{REPORT}/{RETRIEVE}'
RPT_FORM_W_NS = f'/{REPORT}/{FORM}'
RPT_DESTS_W_NS = f'/{REPORT}/{RPT_DESTS}'
IS_VALID_ED_W_NS = f'/{REPORT}/{IS_VALID_ED}'
CATS_W_NS = f'/{API_TYPES}/{CATS}'
SERVERS_W_NS = f'/{INFRA_DATA}/{SERVERS}'
KEY_TYPES_W_NS = f'/{API_TYPES}/{KEY_TYPES}'
STYPES_W_NS = f'/{API_TYPES}/{STYPES}'
DATE_RANGE_W_NS = f'/{API_DATA}/{DATE_RANGE}'
MISSING_DATA_W_NS = f'/{API_TYPES}/{MDATA_EP}'
ADD_API_W_NS = f'/{ADD_API}{CREATE_API}'
API_FORM_W_NS = f'/{ADD_API}{API_FORM}'
API_FORM_LIST_W_NS = f'/{ADD_API}{API_FORM}/{LIST}'
HMDA_STATE_FORM_W_NS = f'/{HMDA_DATA}/{STATE}/{FORM}'
HMDA_STATE_LIST_W_NS = f'/{HMDA_DATA}/{STATE}/{LIST}'
HMDA_AGGR_FORM_W_NS = f'/{HMDA_DATA}/{AGGR}/{FORM}'
HMDA_AGGR_LIST_W_NS = f'/{HMDA_DATA}/{AGGR}/{LIST}'
HMDA_FIELDS_W_NS = f'/{HMDA_DATA}/{FIELDS}'
AMI_FORM_W_NS = f'/{DMM_DATA}/{AMI}/{FORM}'
AMI_FIELDS_W_NS = f'/{DMM_DATA}/{AMI}/{FIELDS}'
AMI_LIST_W_NS = f'/{DMM_DATA}/{AMI}/{LIST}'
AMI_MAP_W_NS = f'/{DMM_DATA}/{AMI}/{MAP}'
COUNTRIES_W_NS = f'/{GEO_DATA}/{COUNTRIES}'
USCNT_RETRIEVE_W_NS = f'/{GEO_DATA}/{USCNT}/{RETRIEVE}'
USCNT_FORM_W_NS = f'/{GEO_DATA}/{USCNT}/{FORM}'
USCNT_FIELDS_W_NS = f'/{GEO_DATA}/{USCNT}/{FIELDS}'
USCNT_MAP_W_NS = f'/{GEO_DATA}/{USCNT}/{MAP}'
MENUS_W_NS = f'{MENUS}'

# For the frontend:
ENDPOINTS_MAP = {
    # These first two are being re-considered:
    'QueryForm': '/query/form',
    'APIs': f'/{API_DATA}',
    'AuthKey': VALID_KEY_W_NS,
    'AddRecip': ADD_RECIP_W_NS,
    'AddAPI-form': API_FORM_W_NS,
    'AddAPI-form-list': API_FORM_LIST_W_NS,
    'AMIForm': AMI_FORM_W_NS,
    'AMIFields': AMI_FIELDS_W_NS,
    'AMIList': AMI_LIST_W_NS,
    'AMIMap': AMI_MAP_W_NS,
    'Categories': CATS_W_NS,
    'Countries': COUNTRIES_W_NS,
    'CreateAPI': ADD_API_W_NS,
    'CreateReport': CREATE_RPT_W_NS,
    'DateRange': DATE_RANGE_W_NS,
    'DeleteReport': DELETE_RPT_W_NS,
    'HMDAAggrForm': HMDA_AGGR_FORM_W_NS,
    'HMDAAggrQuery': HMDA_AGGR_LIST_W_NS,
    'HMDAFieldsList': HMDA_FIELDS_W_NS,
    'HMDAStateForm': HMDA_STATE_FORM_W_NS,
    'HMDAStateQuery': HMDA_STATE_LIST_W_NS,
    'Login': LOGIN_W_NS,
    'ListRecips': LIST_RECIP_W_NS,
    'ListReports': LIST_RPT_W_NS,
    'Menus': MENUS_W_NS,
    'MissingData': f'{MISSING_DATA_W_NS}/{MAP}',
    'ReplaceRecip': REPLACE_RECIPS_W_NS,
    'RptDests': f'{RPT_DESTS_W_NS}/{LIST}',
    'RptDestsAuthList': f'{RPT_DESTS_W_NS}/{AUTH_USERS}/{LIST}',
    'ResetTok': PW_RESET_TOK_W_NS,
    'ResetPW': RESET_PW_W_NS,
    'ReportForm': RPT_FORM_W_NS,
    'RetrieveReport': RETRIEVE_RPT_W_NS,
    'SaveReport': SAVE_RPT_W_NS,
    'Search': f'/{APISEARCH}',
    'ServerMap': f'{SERVERS_W_NS}/{MAP}',
    'Signup': SIGNUP_W_NS,
    'STypes': f'{STYPES_W_NS}/{MAP}',
    'USCountyRetrieve': USCNT_RETRIEVE_W_NS,
    'USCountyForm': USCNT_FORM_W_NS,
    'USCountyFields': USCNT_FIELDS_W_NS,
    'USCountyMap': USCNT_MAP_W_NS,
    'ValidEditor': IS_VALID_ED_W_NS,
}

# The following is for our tests... don't put an endpoint
# in here if you don't mean to test it:
VALID_ENDPOINTS = [SIGNUP_W_NS, LOGIN_W_NS, CREATE_RPT_W_NS, HELLO,
                   CATS_W_NS, f'{STYPES_W_NS}/{LIST}']

SUCCESS = 0
TEST_JSON = 'api_server/test.json'


@api.route(HELLO)
class Hello(Resource):
    """
    A simple endpoint to ping and see if the server is running.
    """
    def get(self):
        """
        Responds with {MESSAGE: "Hello, World!"}
        """
        return {MESSAGE: "Hello, World!"}

    def post(self):
        """
        Just testing having post and get in the same class.
        """
        return {MESSAGE: "Hello, World!"}


@menus.route('/<menu_name>')
class Menus(Resource):
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Not Found')
    def get(self, menu_name):
        """
        Get a menu based upon an agreed menu name.
        """
        menu = mnu.get_menu(menu_name)
        if menu == mnu.NOT_FOUND:
            raise wz.NotFound(f'{menu_name=} not found')
        else:
            return menu.to_json()


EP_MAP_KEY = 'Endpoint Map'


@endpoints.route(f'/{MAP}')
class EndpointsMap(Resource):
    """
    A mapping of names to endpoints for the front end.
    """
    def get(self):
        """
        Returns a map of meaningful names for endpoints to URLs.
        """
        return {EP_MAP_KEY: ENDPOINTS_MAP}


@endpoints.route(f'/{LIST}')
class Endpoints(Resource):
    """
    This endpoint lists all of our endpoints.
    For this endpoint only, it is OK to have lots of code in here, since
    this endpoint deals with endpoints.
    """
    def get(self):
        """
        List our endpoints and their documentation.
        """
        invalid_rules = [
            "/",
            "/swagger.json",
            "/swaggerui/<path:filename>",
            "/static/<path:filename>"
        ]

        rules = list(rule for rule in app.url_map.iter_rules())
        rules = filter(lambda r: r.rule not in invalid_rules, rules)

        endpoints = dict()
        for rule in rules:
            endpoints[rule.rule] = self._rule_docs(rule)

        return {ENDPOINT_STR: endpoints}

    @staticmethod
    def _rule_docs(rule: Rule):
        """
        For the given rule, assemble all supported HTTP methods and their
        documentation.
        """
        rule_class = app.view_functions[rule.endpoint].view_class
        methods = list(app.view_functions[rule.endpoint].methods)
        methods = map(lambda x: x.lower(), methods)

        method_dict = {}
        for m in methods:
            rule_func = getattr(rule_class, m)
            doc = rule_func.__doc__.strip() if rule_func.__doc__ else None
            method_dict[m] = doc

        return method_dict


@payment.route(PAY_PROV_WEBHOOK)
class PayProvWebhook(frx.Resource):
    """
    Webhook for our payment provider's use.
    """
    def post(self):
        return sb.pay_prov_webhook(
            request.headers,
            request.get_data(as_text=True)
        )


@api.route(f'/{sfa.SFA_DIR}')
@api.route(f'/{sfa.SFA_DIR}/<path:path>')
class SFAHome(Resource):
    """
    Not clear how this is different from Dashboard?
    """
    def get(self, path=None):
        """
        Return a page from the sfa dashboard.
        """
        if not path:
            return redirect(f'/{DASHBOARD}/{wd.DEF_PAGE}')
        return redirect(f'/{DASHBOARD}/{path}')


@api.route(f'/{DASHBOARD}')
@api.route(f'/{DASHBOARD}/<path:path>')
class Dashboard(Resource):
    """
    Our class for handling static web pages served from our flaskrestx server.
    """
    def get(self, path=None):
        """
        Return a page from a dashboard.
        """
        if not path:
            return redirect(f'/{DASHBOARD}/{wd.DEF_PAGE}')
        else:
            full_path = wd.get_path(topdir=PROJ_DIR, path=path)
            with open(full_path, 'rb') as page:
                return make_response(page.read())


@api_types.route(f'/{CATS}')
@api_types.route(f'/{CATS}/{MAP}')
class CatMap(Resource):
    """
    This endpoint returns all data source categories, mapped
    by cat_code.
    """
    def get(self):
        """
        Returns our data source categories as a dictionary.
        """
        return repo.fetch_cats()


@api_types.route(f'/{CATS}/{LIST}')
class CatList(Resource):
    """
    This endpoint lists all data source categories.
    """
    def get(self):
        """
        Returns our data source categories as a list.
        """
        return {"Categories": repo.fetch_cats(fmt=repo.LIST)}


@api_types.route(f'/{CATS}/{REFRESH}')
class CatRefresh(Resource):
    """
    This endpoint lists all data source categories.
    """
    def put(self):
        """
        Returns our data source categories as a list.
        """
        return repo.refresh_cats()


@api_types.route(f'/{STYPES}/{LIST}')
class Frequencies(Resource):
    """
    This endpoint lists all valid freqs: these are varieties of date
    series our system can handle.
    """
    def get(self):
        """
        Returns a list of valid freqs.
        """
        return {"STypes": frq.get_valid_freqs()}


STYPE_MAP = "SType Map"


@api_types.route(f'/{STYPES}/{MAP}')
class FreqMap(Resource):
    """
    This endpoint maps valid freqs to their meaning in English.
    We could add a `lang` param to get other languages.
    """
    @api.doc(params={API_IDS: 'Optional, comma sep. list of API IDs'})
    def get(self):
        """
        Returns a map of freqs to their meaning.
        """
        freq_map = frq.get_freq_map().copy()
        args = acmn.get_args_from_req(request)
        if API_IDS in args:
            seen_freqs = []
            for dsrc_id in args[API_IDS].split(','):
                freq_id = dsrc_repo.get_ds_freq(dsrc_id)
                seen_freqs.append(freq_id)
            to_del = []
            for freq_id in freq_map:
                if freq_id not in seen_freqs:
                    to_del.append(freq_id)
            for freq_id in to_del:
                del freq_map[freq_id]
        return {STYPE_MAP: freq_map}


MISSING_DATA_MAP = 'Missing Data Map'


@api_types.route(f'/{MDATA_EP}/{MAP}')
class MissingDataMap(Resource):
    """
    This endpoint maps key types to their meaning in English.
    We could add a `lang` param to get other languages.
    """
    def get(self):
        """
        Returns a map of missing data handlers to their meaning.
        """
        return {MISSING_DATA_MAP: md.get_missing_data_map()}


KEYTYPE_MAP = 'KeyType Map'


@api_types.route(f'/{KEY_TYPES}/{MAP}')
class KeyTypeMap(Resource):
    """
    This endpoint maps key types to their meaning in English.
    We could add a `lang` param to get other languages.
    """
    def get(self):
        """
        Returns a map of key types to their meaning.
        """
        return {KEYTYPE_MAP: pk.get_key_type_map()}


@api_types.route(f'/{DOMAINS}/{LIST}')
class Domains(Resource):
    """
    This endpoint lists all valid domains: these are
    ways of interpolating and expanding data.
    """
    def get(self):
        """
        Returns a list of valid domains.
        """
        return {"Domains": dom.get_valid_domains()}


# This is a sample: other fields are possible.
# We do not validate against this model.
NEW_DS_FLDS = api.model('AddNewDataSource', {
    "user": fields.String,
    "auth_key": fields.String,
    "name": fields.String,
    "cat_code": fields.String,
    "freq": fields.String,
    "domain": fields.String,
    "descr": fields.String,
    "creator": fields.String,
    "cite": fields.String,
})


@add_api.route(f'/{CREATE}/<source>')
class AddNewDataSource(Resource):
    """
    Add a new data source to the db.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_ACCEPTABLE, 'Not acceptable')
    @api.expect(NEW_DS_FLDS)
    def put(self, source):
        """
        Add a new data source.
        Should be idempotent!
        The model offered is only a sample: other fields are possible.
        """
        new_dsrc = None
        jdata = request.json
        try:
            new_dsrc = adder.from_dict(source, jdata)
        except Exception as err:
            raise wz.NotAcceptable(f'Data source initialization error: {err=}')
        # to_db should be wrapped into repo code!
        try:
            ret = new_dsrc.to_db(pass_phrase=jdata[PASS_PHRASE],
                                 user=jdata.get(USER, ''))
            if ret is None:
                raise wz.NotAcceptable(f'Data for {source} was not accepted.')
        except ValueError as e:
            raise wz.NotAcceptable(str(e))
        dsrc_repo.add_data_source(new_dsrc.to_json())
        return {MESSAGE: 'Data source added!'}


@add_api.route(f'/{FORM}/{LIST}')
class ListAPIForms(Resource):
    """
    What types of APIs can a user add?
    Find out here!
    """
    def get(self):
        return {'Add APIs Menu':
                adder.get_source_map()}


@add_api.route(f'{API_FORM}/<source>')
class APIForm(Resource):
    """
    Fetches form for creating a new API.
    """
    def get(self, source):
        """
        Fetches form for creating a new API.
        """
        return {
            "Add API form": adder.get_form_flds(source),
        }


@report.route(f'/{LIST}/<user_id>')
class ListReports(Resource):
    def get(self, user_id):
        """
        Retrieves all reports for `user_id`.
        """
        reports = rpts.fetch_rpts_by_user(user_id)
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


@report.route(f'/{CREATE}')
class CreateReport(Resource):
    """
    Create a report.
    Class name will be changed, but one thing at a time!
    """
    @api.doc(params=rparam.get_form_descr())
    def get(self):
        """
        Create a report.
        """
        try:
            args = acmn.get_args_from_req(request)
            qrys.add_query(args)
            dset = rq.handle_fetch_req(args)
            resp = make_response(dset)
            fmt = args.get(FMT, rpt.JSON)
            return RESPONSES[fmt](resp, dset)
        except Exception as e:  # probably external API down or somefin'
            raise wz.ServiceUnavailable('This data is '
                                        + 'temporarily unavailable:'
                                        + str(e))


@report.route(f'/{DELETE}/<rpt_id>')
class DeleteReport(Resource):
    """
    Delete a report.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Report not found')
    def delete(self, rpt_id):
        """
        Delete a previously saved report.
        """
        try:
            rpts.del_rpt(rpt_id)
            return {MESSAGE: 'Report successfully deleted'}
        except ValueError:
            raise wz.NotFound(f'Report ID not found: {rpt_id}')


rpt_sections_fields = api.model('Report sections', {
    rpts.NAME: fields.String,
    rpts.TEXT: fields.String,
    rpts.ENABLED: fields.Boolean
})

user_col_flds = api.model('User columns', {
    rpts.COL_NAME: fields.String,
    rpts.COL_FORMULA: fields.String
})

save_rpt_fields = api.model('Save report', {
    # description doesn't seem to get used in Swagger!
    rpts.QRY_PARAMS: fields.String(description='Like param1=val1&param2=val2'),
    rpts.USER: fields.String,
    rpts.SECTIONS: fields.List(fields.Nested(rpt_sections_fields)),
    rpts.EXPIRE_DATE: fields.String(description='YYYY/MM/DD'),
    rpts.RPT_TEXT: fields.String,
    rpts.RPT_TITLE: fields.String,
    rpts.RPT_DEST: fields.String,
    rpts.USER_COLS: fields.List(fields.Nested(user_col_flds)),
})


@report.route(f'/{SAVE}')
class SaveReport(Resource):
    """
    Save a report.
    """
    @api.expect(save_rpt_fields)
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_ACCEPTABLE, 'Not acceptable')
    def post(self):
        """
        Save a report for later viewing.
        """
        params = request.json  # just to reduce clutter!
        try:
            return rpts.create_rpt(
                params[rpts.QRY_PARAMS], params[rpts.USER],
                params[rpts.SECTIONS], params[rpts.RPT_TITLE],
                user_cols=params.get(rpts.USER_COLS, None),
                exp_date=params.get(rpts.EXPIRE_DATE, None),
                rpt_text=params.get(rpts.RPT_TEXT, ''),
                rpt_dest=params.get(rpts.RPT_DEST, ''))
        except ValueError as err:
            raise wz.NotAcceptable(f'Save report error: {err=}')


RPT_DATA = 'rpt_data'


@report.route(f'/{RETRIEVE}/<rpt_key>')
class RetrieveReport(Resource):
    """
    retrieve a report.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Not Found')
    @api.response(HTTPStatus.BAD_REQUEST, 'Bad Request')
    def get(self, rpt_key):
        """
        Retrieve a report.
        """
        rpt_specs = rpts.fetch_rpt(rpt_key)
        if rpt_specs is None:
            raise wz.NotFound(f'Report ID {rpt_key} not found.')
        try:
            args = acmn.get_args_from_str(rpt_specs[rpts.QRY_PARAMS])
        except ValueError as e:
            raise wz.BadRequest(str(e))
        dset = rq.get_ret_data(args)
        ret_data = dset.to_json()
        ret = {rpts.RPT_TITLE: rpt_specs.get(rpts.RPT_TITLE, ''),
               rpts.RPT_TEXT: rpt_specs.get(rpts.RPT_TEXT, ''),
               rpts.SECTIONS: rpt_specs.get(rpts.SECTIONS),
               rpts.USER_COLS: rpt_specs.get(rpts.USER_COLS),
               RPT_DATA: ret_data, }
        return ret


@report.route(f'/{IS_VALID_ED}')
class IsValidEditor(Resource):
    """
    Can user edit rpt_id?
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.FORBIDDEN, 'Forbidden')
    @api.doc(params={RPT_ID: 'Report ID',
                     USER: 'User ID'})
    def get(self):
        args = acmn.get_args_from_req(request)
        if not rpts.is_valid_editor(args[RPT_ID], args[USER]):
            raise wz.Forbidden(f'{args[USER]} cannot edit this report.')
        return 'Valid editor'


@report.route(f'/{RPT_DESTS}/{LIST}')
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


@report.route(f'/{RPT_DESTS}/{AUTH_USERS}/{LIST}')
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


@report.route(f'/{FORM}')
class ReportForm(Resource):
    """
    Get a description of the form to fill out to generate a report.
    """
    def get(self):
        """
        Get the form needed to generate a report.
        """
        return {RPT_FORM: rparam.get_rpt_params()}


if __name__ == "__main__":
    log_info("Warning: you should use local.sh to run the server.")
    app.run(host=LOCAL_HOST, port=DEF_PORT, threaded=False, processes=1)
