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

from flask import (
    Flask, request, make_response, redirect, Response
)
from flask_cors import CORS
import flask_restx as frx
from flask_restx import Resource, Api, fields, Namespace
import werkzeug.exceptions as wz
from werkzeug.routing import Rule

import dashboards.sfa as sfa
import dashboards.which_dash as wd
import user_auth as ua
import subscription as sb

import common.api_common as acmn
from common.api_consts import USER
from common.constants import START_DATE, END_DATE
from common.log import log_info

import ami.ami_fields as amiflds
import ami.ami_form as amiform
import ami.ami_query as amiqry

import api_server.run_query as rq
from api_server.menus import (
    AMI, USCNT,
    AMIS, USCNTS,
    DMM_DATA, GEO_DATA,
)
import api_server.menus as mnu

import data.data_fmts as dfmt
import data.domain as dom
import data.freq as frq
import data.queries as qrys
import data.reports as rpts
import data.rpt_dest as rd
import data.servers as srv
import data.time_series as ts
import data.users as usr
import data.utils.api_summary as apisum

import datasource.primary_key as pk
import datasource.data_source as dsrc
import datasource.ds_adder as adder
import datasource.data_repos.data_repo as repo
import datasource.data_repos.data_source_repo as dsrc_repo
import datasource.data_repos.country_repo as crepo
import datasource.data_repos.state_repo as srepo
import datasource.missing_data as md

import hmda.flds_interface as hmdaflds
import hmda.state_query as sq
import hmda.state_query_form as sqf
import hmda.aggr_query as aq
import hmda.aggr_query_form as aqf

import geo_data.county_fields as cntflds
import geo_data.county_form as cntform
import geo_data.county_query as cntqry

import report.data_set as ds
import report.rpt as rpt
import report.rpt_params as rparam

app = Flask(__name__, static_folder=wd.STATIC_DIR)
app.config['RESTX_ERROR_404_HELP'] = False
app.config['JSON_SORT_KEYS'] = False

AUTH_KEY = 'Auth-Key'

SWAG_AUTH_TYPE_FIELD = 'type'
SWAG_AUTH_TYPE = 'apiKey'
SWAG_AUTH_LOC_FIELD = 'in'
SWAG_AUTH_LOC = 'in'
SWAG_AUTH_NM_FIELD = 'name'
authorizations = {
    AUTH_KEY: {
        SWAG_AUTH_TYPE_FIELD: SWAG_AUTH_TYPE,
        SWAG_AUTH_LOC_FIELD: SWAG_AUTH_LOC,
        SWAG_AUTH_NM_FIELD: AUTH_KEY
    }
}

PASS_PHRASE = dsrc.PASS_PHRASE

CORS(app)
api = Api(app, authorizations=authorizations)

DEF_PORT = 8000
LOCAL_HOST = '127.0.0.1'

PROJ_DIR = os.getenv('PROJ_DIR', default='')

REQ_API_FLDS = [ds.NAME, ds.DESCR, ds.DTYPE, ds.STYPE, ds.OUR_HDRS,
                ds.API_RESP_HDRS, ds.COLS, ds.DATA]

# Endpoint constants
ENDPOINT_STR = 'Available endpoints'
RPT_DEST_STR = 'Report destinations'
RPT_LIST_STR = 'Reports'
NEW_RECIPS_KEY = 'New recipients'

# Fields:
USER_ID = 'user_id'
EMAIL = 'email'
PASSWORD = 'password'
FIRST_NAME = 'first_name'
LAST_NAME = 'last_name'
ORG = 'org'
LIST = 'list'
MAP = 'map'
REFRESH = 'refresh'
DATA = 'data'
AUTH_USERS = 'auth_users'
API_IDS = rparam.API_IDS
DATE_RANGE = rparam.DATE_RANGE
STYPES = rparam.STYPES
ADD = 'add'
REPLACE = 'replace'
CREATE = 'create'
RETRIEVE = 'retrieve'
SAVE = 'save'
DELETE = 'delete'
FORM = 'form'
TOKEN = 'pw_reset_token'
IS_VALID_ED = 'is_valid_ed'
RPT_ID = 'rpt_id'

# new rule: the slashes (/) should NEVER be in constants
# unless the constant is a cat of two constants and needs the slash
# in between. The existing slashes will be eliminated CAUTIOUSLY.
PW_RESET_TOK = 'pw_reset_token'
SIGNUP = 'signup'
LOGIN = 'login'
RESET_PW = 'reset_pw'
VALID_KEY = 'valid_key'
RPT_DESTS = 'rpt_dests'
RPT_RECIPS = usr.RPT_RECIPS
APISEARCH = 'search'
CATS = 'Categories'
COUNTRIES = 'Countries'
STATES = 'States'
KEY_TYPES = 'KeyTypes'
DOMAINS = 'Domains'
MDATA_EP = 'MissingData'
SERVERS = 'Servers'

HELLO = '/hello'
CHECKOUT_SESSION = f'/checkout_session/{CREATE}'
PAY_PROV_WEBHOOK = '/pay_prov_webhook'
CUSTOMER_PORTAL = f'/customer_portal_session/{CREATE}'
DASHBOARD = 'dashboard'
CREATE_API = f'/{CREATE}'
API_FORM = f'/{FORM}'
FMT = 'fmt'
FMT_DESCR = f'Valid formats: {dfmt.get_valid_fmts()}, default: json'
# prefix in JSON return:
API_PRE = 'APIs'
MESSAGE = 'message'

# Endpoint categories
PAYMENT = 'payment'
API_TYPES = 'api_types'
ACCOUNT = 'account'
ADD_API = 'add_api'
APIS = 'APIs'
ENDPOINTS = 'endpoints'
HMDA_DATA = 'HMDAData'
INFRA = 'infrastruct'
REPORT = 'report'
MENUS = 'menus'

# types of HMDA data
STATE = 'state'
AGGR = 'aggregate'
FIELDS = 'fields'

payment = Namespace(PAYMENT, 'Payments')
api.add_namespace(payment, path='')
api_types = Namespace(API_TYPES, 'API type info')
api.add_namespace(api_types)
account = Namespace(ACCOUNT, 'User Accounts')
api.add_namespace(account)
add_api = Namespace(ADD_API, 'Adding APIs')
api.add_namespace(add_api)
api_data = Namespace(APIS, 'Getting info about APIs')
api.add_namespace(api_data)
dmm_data = Namespace(DMM_DATA, 'Data our company stores')
api.add_namespace(dmm_data)
endpoints = Namespace(ENDPOINTS, 'Getting data about our endpoints.')
api.add_namespace(endpoints)
geo_data = Namespace(GEO_DATA, 'Getting data about our geographical data.')
api.add_namespace(geo_data)
hmda_data = Namespace(HMDA_DATA, 'Data from the Home Mortgage Disclosure Act')
api.add_namespace(hmda_data)
infra = Namespace(INFRA, 'Getting data about our infrastructure.')
api.add_namespace(infra)
report = Namespace(REPORT, 'Specifying and creating a report')
api.add_namespace(report)
menus = Namespace(MENUS, 'Serving various menus')
api.add_namespace(menus)

# Now add the namespace (NS) to the endpoints:
DMM_DATA_W_NS = f'{DMM_DATA}'
SIGNUP_W_NS = f'/{ACCOUNT}/{SIGNUP}'
LOGIN_W_NS = f'/{ACCOUNT}/{LOGIN}'
PW_RESET_TOK_W_NS = f'/{ACCOUNT}/{PW_RESET_TOK}'
RESET_PW_W_NS = f'/{ACCOUNT}/{RESET_PW}'
VALID_KEY_W_NS = f'/{ACCOUNT}/{VALID_KEY}'
ADD_RECIP_W_NS = f'/{ACCOUNT}/{RPT_RECIPS}/{ADD}'
REPLACE_RECIPS_W_NS = f'/{ACCOUNT}/{RPT_RECIPS}/{REPLACE}'
LIST_RECIP_W_NS = f'/{ACCOUNT}/{RPT_RECIPS}/{LIST}'
CREATE_RPT_W_NS = f'/{REPORT}/{CREATE}'
DELETE_RPT_W_NS = f'/{REPORT}/{DELETE}'
LIST_RPT_W_NS = f'/{REPORT}/{LIST}'
SAVE_RPT_W_NS = f'/{REPORT}/{SAVE}'
RETRIEVE_RPT_W_NS = f'/{REPORT}/{RETRIEVE}'
RPT_FORM_W_NS = f'/{REPORT}/{FORM}'
RPT_DESTS_W_NS = f'/{REPORT}/{RPT_DESTS}'
IS_VALID_ED_W_NS = f'/{REPORT}/{IS_VALID_ED}'
CATS_W_NS = f'/{API_TYPES}/{CATS}'
COUNTRIES_W_NS = f'/{GEO_DATA}/{COUNTRIES}'
SERVERS_W_NS = f'/{INFRA}/{SERVERS}'
KEY_TYPES_W_NS = f'/{API_TYPES}/{KEY_TYPES}'
STYPES_W_NS = f'/{API_TYPES}/{STYPES}'
DATE_RANGE_W_NS = f'/{APIS}/{DATE_RANGE}'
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
USCNT_RETRIEVE_W_NS = f'/{GEO_DATA}/{USCNT}/{RETRIEVE}'
USCNT_FORM_W_NS = f'/{GEO_DATA}/{USCNT}/{FORM}'
USCNT_FIELDS_W_NS = f'/{GEO_DATA}/{USCNT}/{FIELDS}'
USCNT_MAP_W_NS = f'/{GEO_DATA}/{USCNT}/{MAP}'
MENUS_W_NS = f'{MENUS}'

# For the frontend:
ENDPOINTS_MAP = {
    # These first two are being re-considered:
    'QueryForm': '/query/form',
    'APIs': f'/{APIS}',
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


def get_req_headers(request):
    return dict(request.headers)


def split_list(args, fld_nm):
    if isinstance(args.get(fld_nm), str):
        args[fld_nm] = args[fld_nm].split(',')
    return args.get(fld_nm)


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


@geo_data.route(f'/{COUNTRIES}/{MAP}')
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


@geo_data.route(f'/{STATES}/{MAP}')
class StateMap(Resource):
    """
    This endpoint lists all US states.
    """
    def get(self):
        """
        Returns our states as a dictionary.
        """
        return {"States": srepo.fetch_states()}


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


signup_fields = api.model('SignUp', {
    EMAIL: fields.String,
    PASSWORD: fields.String,
    FIRST_NAME: fields.String,
    LAST_NAME: fields.String,
    ORG: fields.String
})


SAMPLE_PASSWORD = 'valid_password'


SAMPLE_SIGNUP_FLDS = {
    EMAIL: 'valid_email@validurl.com',
    PASSWORD: SAMPLE_PASSWORD,
    FIRST_NAME: 'George',
    LAST_NAME: 'Stephanopolous',
    ORG: 'Your Company',
}


def signup(email, passwd, fname, lname, org=None):
    """
    Little func to share with tests.
    """
    return ua.signup(email, passwd, fname, lname, org=org)


@account.route(f'/{SIGNUP}')
class SignUp(Resource):
    """
    For signing up a user.
    """
    @api.expect(signup_fields)
    def post(self):
        """
        Create user and return an auth key.
        The major failure we anticipate is when the user already exists.
        """
        args = request.json
        try:
            auth_key = signup(args[EMAIL], args[PASSWORD], args[FIRST_NAME],
                              args[LAST_NAME], args.get(ORG))
            return {AUTH_KEY: auth_key}
        except ValueError as e:
            raise wz.Conflict(f'Could not sign up user: {str(e)}')


login_fields = api.model('Login', {
    EMAIL: fields.String,
    PASSWORD: fields.String
})


@account.route(f'/{LOGIN}')
class Login(Resource):
    """
    For user login.
    """
    @api.expect(login_fields)
    def post(self):
        """
        Login and return an auth key.
        """
        if auth_key := ua.login(request.json[EMAIL], request.json[PASSWORD]):
            return {AUTH_KEY: auth_key}
        else:
            raise wz.Unauthorized("Your email or password is invalid.")


SERVER = 'server'


@account.route(f'/{PW_RESET_TOK}/<email>')
class ReqPwReset(Resource):
    """
    Handles requests for a token to reset a user's password.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_ACCEPTABLE, 'Not acceptable')
    @api.doc(params={SERVER: 'Optional server to use in reset link.'})
    def get(self, email):
        """
        Sends password reset link to user.
        """
        args = acmn.get_args_from_req(request)
        tok = ua.create_pw_reset_token(email)
        if not tok:
            raise wz.NotAcceptable(f"Can't create password reset: {email=}")
        ua.send_pw_reset(tok, email, base_url=args.get(SERVER, None))


NEW_PW = 'new_password'


reset_pw_fields = api.model('ResetPassword', {
    USER_ID: fields.String,
    TOKEN: fields.String,
    NEW_PW: fields.String,
})


@account.route(f'/{RESET_PW}')
class ResetPw(Resource):
    """
    Resets a user's password.
    """
    @api.expect(reset_pw_fields)
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_ACCEPTABLE, 'Not acceptable')
    def patch(self):
        """
        Resets the user's password if they have a valid token.
        """
        try:
            args = request.json
            return ua.reset_pw(args[USER_ID], args[TOKEN], args[NEW_PW])
        except Exception as err:
            raise wz.NotAcceptable(f'Password reset error: {str(err)}')


@account.route(f'/{VALID_KEY}')
class IsValidKey(Resource):
    """
    Indicates whether the provided auth key is valid.
    """
    @api.doc(security=AUTH_KEY)
    def get(self):
        """
        If the headers contain a valid key, responds with 200-OK;
        401-unauthorized otherwise.
        """
        hdrs = get_req_headers(request)
        auth_key = ''
        if AUTH_KEY in hdrs:
            auth_key = AUTH_KEY
        else:
            raise wz.Unauthorized('Login key missing from headers.')
        valid = ua.is_valid_key(hdrs[auth_key])
        if not valid:
            raise wz.Unauthorized(f'Invalid login key: {auth_key=}')
        else:
            return {AUTH_KEY: 'valid'}


RECIP_EMAIL = 'recip_email'
add_recip_fields = api.model('AddRecip', {
    USER_ID: fields.String,
    RECIP_EMAIL: fields.String,
})


@account.route(f'/{RPT_RECIPS}/{ADD}')
class AddRecip(Resource):
    """
    Add a report recipient to a user's account.
    """
    @api.expect(add_recip_fields)
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_ACCEPTABLE, 'Not acceptable')
    def post(self):
        user_id = request.json[USER_ID]
        new_recip = request.json[RECIP_EMAIL]
        try:
            if not usr.add_rpt_recip(user_id, new_recip):
                raise wz.NotAcceptable('The user email does not exit.')
            else:
                return {'Recipient added': new_recip}
        except Exception as e:
            raise wz.NotAcceptable(f'Bad data: {str(e)}')


NEW_RECIPS = 'new_recips'
replace_recips_fields = api.model('ReplaceRecips', {
    USER_ID: fields.String,
    NEW_RECIPS: fields.String,
})


@account.route(f'/{RPT_RECIPS}/{REPLACE}')
class ReplaceRecips(Resource):
    """
    Replace report recipients for a user's account.
    """
    @api.expect(replace_recips_fields)
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_ACCEPTABLE, 'Not acceptable')
    def post(self):
        user_id = request.json[USER_ID]
        new_recips = request.json.get(NEW_RECIPS, [])
        if new_recips:
            new_recips = acmn.list_from_sep_args(new_recips)
        if not usr.replace_rpt_recips(user_id, new_recips):
            raise wz.NotAcceptable(f'No such user: {user_id=}')
        else:
            return {NEW_RECIPS_KEY: new_recips}


@account.route(f'/{RPT_RECIPS}/{LIST}/<user_id>')
class ListRecips(Resource):
    """
    List recipients associated to a user's account.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Not found')
    def get(self, user_id):
        recips = usr.get_rpt_recips(user_id)
        if recips is None:
            raise wz.NotFound(f'{user_id=} not found')
        else:
            return recips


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


SERVERS_KEY = 'Servers'


@infra.route(f'/{SERVERS}/{MAP}')
class ServerMap(Resource):
    """
    Get a map of our servers.
    """
    def get(self):
        servers = srv.get_servers_map()
        return {SERVERS_KEY: servers}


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


CAT = 'cat'
SUBSET = 'subset'


@api_data.route('')
class APIs(Resource):
    """
    This endpoint lists all available external APIs.
    If `cat` is present get APIs only for that category.
    If `subset` is present get APIs only for that subset.
    """
    @api.doc(params={
        CAT: "If not None, get just this category.",
        SUBSET: "If not None, get APIs belonging to just this subset.",
    })
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Not Found')
    def get(self):
        """
        Responds with a full listing of all active APIs, or
        filtered by `CAT` and/or `SUBSET` if present.
        """
        args = acmn.get_args_from_req(request)
        return dsrc_repo.get_data_sources(cat_code=args.get(CAT),
                                          subset=args.get(SUBSET))


@api_data.route(f'/{LIST}')
class APISummary(Resource):
    """
    This endpoint summarizes all available external APIs.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Not Found')
    def get(self):
        """
        Responds with summary information on all APIs.
        """
        return {API_PRE: apisum.get_summary()}


@api_data.route('/<api_id>')
class APIInfo(Resource):
    """
    Fetch our info about a data source.
    """
    def get(self, api_id):
        """
        Fetch our info about a data source.
        """
        data_src_json = dsrc_repo.get_data_source_json(api_id)
        if data_src_json:
            return {"API info": data_src_json}
        else:
            raise wz.NotFound(f'No data source with {api_id=}')


DATE_RANGE_NM = "Date Range"


@api_data.route(f'/{DATE_RANGE}')
class APIDates(Resource):
    """
    Find out start and end dates for a set of APIs.
    """
    @api.doc(params={API_IDS: 'Comma separated list of data source IDs'})
    def get(self):
        """
        Return start and end dates for a set of APIs.
        A return a `None` means "use all dates."
        """
        args = acmn.get_args_from_req(request)
        earliest_start = None
        latest_end = None
        dsrc_ids = args[API_IDS]
        if not dsrc_ids:
            raise wz.BadRequest('No API IDs in date range request.')
        for dsrc_id in dsrc_ids.split(','):
            start_date = dsrc_repo.get_ds_start_date(dsrc_id)
            if start_date is None:
                continue
            if earliest_start is None or start_date < earliest_start:
                earliest_start = start_date
            end_date = dsrc_repo.get_ds_end_date(dsrc_id)
            if end_date is None:
                continue
            if latest_end is None or end_date > latest_end:
                latest_end = end_date
        return {DATE_RANGE_NM:
                {START_DATE: earliest_start,
                 END_DATE: latest_end}}


@api_data.route(f'/{DATA}/<api_id>')
class APIData(Resource):
    """
    Fetch data from an API with no processing.
    """
    def get(self, api_id):
        """
        Fetches data from api_id with no processing.
        """
        data = dsrc_repo.get_data_source_data(api_id)
        if not data:
            raise wz.NotFound(f'No data for {api_id=}')
        return {"API data": data}


@dmm_data.route('/<name>')
class DMMData(Resource):
    """
    Fetch data from our own DB.
    """
    @api.representation('text/csv')
    def get(self, name):
        """
        Fetches data from our own DB.
        """
        data = ts.fetch_time_series(name, fmt=dfmt.CSV)
        if data is None:
            raise wz.NotFound(f'Time series {name=} not found')
        resp = app.make_response(data)
        resp.headers['Content-Type'] = 'text/csv'
        return resp


@geo_data.route(f'/{USCNT}/{RETRIEVE}/<fips>')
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


@geo_data.route(f'/{USCNT}/{FIELDS}')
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


@geo_data.route(f'/{USCNT}/{FORM}')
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


@geo_data.route(f'/{USCNT}/{MAP}')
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


AMI_FIELDS = 'AMI fields'


@dmm_data.route(f'/{AMI}/{FIELDS}')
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


@dmm_data.route(f'/{AMI}/{FORM}')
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


@dmm_data.route(f'/{AMI}/{LIST}')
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
            amis = amiqry.fetch_amis(params=args)
            if amis is None:
                raise wz.NotFound(f'No data for: {args}')
        except ValueError as e:
            raise wz.BadRequest(f'Bad param: {str(e)}')
        return {AMIS: amis}


@dmm_data.route(f'/{AMI}/{MAP}')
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
            amis = amiqry.fetch_amis_as_dict(params=args)
            if amis is None:
                raise wz.NotFound(f'No data for: {args}')
        except ValueError as e:
            raise wz.BadRequest(f'Bad param: {str(e)}')
        return {AMIS: amis}


HMDA_AGGR_FORM = 'HMDA aggregate form'


@hmda_data.route(f'/{AGGR}/{FORM}')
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


MORT_AGGRS = 'Mortgage Aggregates'


@hmda_data.route(f'/{AGGR}/{LIST}')
class HMDAAggrList(Resource):
    """
    This endpoint returns mortgage aggregates for some fields,
    for some regions.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'State not found')
    @api.doc(params=aqf.get_form_descr())
    def get(self):
        """
        Returns aggregate loan data as a list.
        """
        args = acmn.get_args_from_req(request)
        split_list(args, aqf.FIELDS)
        split_list(args, aqf.STATES)
        aggrs = aq.fetch_aggrs(args.get(aqf.FIELDS, []),
                               # nation=args.get(aqf.NATIONAL, False),
                               states=args.get(aqf.STATES, []))

        if aggrs is None:
            raise wz.NotFound('No data for this query.')
        return {MORT_AGGRS: aggrs}


HMDA_FIELDS = 'HMDA fields'


@hmda_data.route(f'/{FIELDS}')
class HMDAFields(Resource):
    """
    List of HMDA fields with descriptions of values.
    """
    @api.response(HTTPStatus.OK, 'Success')
    def get(self):
        """
        Returns HMDA fields.
        """
        return {HMDA_FIELDS: hmdaflds.get_flds()}


HMDA_STATE_FORM = 'HMDA state form'


@hmda_data.route(f'/{STATE}/{FORM}')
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
HMDA_FETCH_LIMIT = 4000


@hmda_data.route(f'/{STATE}/{LIST}/<state_code>/<year>')
class HMDAStateList(Resource):
    """
    This endpoint lists mortgages from a state.
    """
    params = sqf.get_form_descr()
    params.update(sqf.get_special_params())

    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Data not found')
    @api.response(HTTPStatus.BAD_REQUEST, 'Parameter not found')
    @api.doc(params=params)
    def get(self, state_code, year):
        """
        Returns loan data as a list.
        """
        args = acmn.get_args_from_req(request)
        try:
            loans = sq.fetch_loans(state_code, year,
                                   opt_params=args, limit=HMDA_FETCH_LIMIT)
            if loans is None:
                raise wz.NotFound(f'No data for: {state_code}, {year}')
        except ValueError as e:
            raise wz.BadRequest(f'Bad param: {str(e)}')
        return {MORTGAGES: loans}


@report.route(f'/{LIST}/<user_id>')
class ListReports(Resource):
    def get(self, user_id):
        """
        Retrieves all reports for `user_id`.
        """
        reports = rpts.fetch_rpts_by_user(user_id)
        return {RPT_LIST_STR: reports}


def json_resp(resp, ds) -> Response:
    resp.mimetype = 'application/json'
    return resp


def csv_resp(resp, ds) -> Response:
    resp.mimetype = 'text/csv'
    resp.headers['Content-Disposition'] = \
        f'attachment; filename={ds.name}.csv'
    return resp


def html_resp(resp, ds) -> Response:
    resp.mimetype = 'text/html'
    return resp


RESP_META = {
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
            return RESP_META[fmt](resp, dset)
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


def json_resp(resp, ds) -> Response:
    resp.mimetype = 'application/json'
    return resp


def csv_resp(resp, ds) -> Response:
    resp.mimetype = 'text/csv'
    resp.headers['Content-Disposition'] = \
        f'attachment; filename={ds.name}.csv'
    return resp


def html_resp(resp, ds) -> Response:
    resp.mimetype = 'text/html'
    return resp


if __name__ == "__main__":
    log_info("Warning: you should use local.sh to run the server.")
    app.run(host=LOCAL_HOST, port=DEF_PORT, threaded=False, processes=1)
