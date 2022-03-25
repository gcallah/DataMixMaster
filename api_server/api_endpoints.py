# Copyright 2020 API MixMaster LLC. All rights reserved.
"""
This module contains all of our endpoints, and their documentation.
"""
import os
from http import HTTPStatus

from flask import (
    Flask, request, make_response, redirect,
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

# import common.log as lg
import common.params as prms
from exceptions.exceptions import ExceptionWithCodeAndMsg
from common.log import log_info

import datasource.domain as dom
import datasource.stype as styp
import datasource.wbank_source as wbs
import datasource.fred_source as frs

import data.cats as cats
import data.apis as apis
import data.utils.api_summary as apisum

import api_server.api_common as acmn
import dataset.data_set as ds
import dataset.api as dsapi
from api_server.client import get_page
import api_server.req_handler as rh

app = Flask(__name__)
app.config['RESTX_ERROR_404_HELP'] = False
app.config['JSON_SORT_KEYS'] = False

SWAG_AUTH_TYPE_FIELD = 'type'
SWAG_AUTH_TYPE = 'apiKey'
SWAG_AUTH_LOC_FIELD = 'in'
SWAG_AUTH_LOC = 'in'
SWAG_AUTH_NM_FIELD = 'name'
authorizations = {
    ua.AUTH_KEY: {
        SWAG_AUTH_TYPE_FIELD: SWAG_AUTH_TYPE,
        SWAG_AUTH_LOC_FIELD: SWAG_AUTH_LOC,
        SWAG_AUTH_NM_FIELD: ua.AUTH_KEY
    }
}

CORS(app)
api = Api(app, authorizations=authorizations)

DEF_PORT = 8000
LOCAL_HOST = '127.0.0.1'

ENDPOINT_STR = "Available endpoints"
PROJ_DIR = os.getenv('PROJ_DIR', default='')

REQ_API_FLDS = [ds.NAME, ds.DESCR, ds.DTYPE, ds.STYPE, ds.OUR_HDRS,
                ds.API_RESP_HDRS, ds.COLS, ds.DATA]

checkout_session_fields = api.model('CheckoutSession', {
    sb.USER_EMAIL: fields.String,
    sb.TIER_ID: fields.Integer,
})

customer_portal_fields = api.model('CustomerPortal', {
    sb.USER_EMAIL: fields.String,
})

signup_fields = api.model('SignUp', {
    ua.EMAIL: fields.String,
    ua.PASSWORD: fields.String,
    ua.FIRST_NAME: fields.String,
    ua.LAST_NAME: fields.String,
    ua.ORG: fields.String
})

req_pw_reset_fields = api.model('RequestPasswordReset', {
    ua.EMAIL: fields.String
})

reset_pw_fields = api.model('ResetPassword', {
    ua.USER_ID: fields.Integer,
    ua.PW_RESET_TOK: fields.String,
    ua.NEW_PW: fields.String,
})

# Endpoint constants
LIST = 'list'
MAP = 'map'
CREATE = 'create'
FORMS = 'forms'
SIGNUP = '/signup'
LOGIN = '/login'
PW_RESET_TOK = '/pw_reset_token'
RESET_PW = '/reset_pw'
VALID_KEY = '/valid_key'
ENDPOINTS = '/endpoints'
APISEARCH = '/search'
CATS = '/Categories'
STYPES = '/STypes'
DOMAINS = '/Domains'
FETCH = '/fetch_data'
HELLO = '/hello'
CHECKOUT_SESSION = f'/checkout_session/{CREATE}'
PAY_PROV_WEBHOOK = '/pay_prov_webhook'
CUSTOMER_PORTAL = f'/customer_portal_session/{CREATE}'
DASHBOARD = '/dashboard'
ADD_WBANK = f'/{CREATE}/WorldBank'
ADD_FRED = f'/{CREATE}/FRED'
WBANK_FORM = f'/{FORMS}/WorldBank'
FRED_FORM = f'/{FORMS}/FRED'

# Endpoint categories
PAYMENT = 'payment'
API_TYPES = 'api_types'
ACCOUNT = 'account'
ADD_API = 'add_api'
APIS = 'APIs'

# Now the full paths to the endpoints:
SIGNUP_W_NS = f'/{ACCOUNT}{SIGNUP}'
LOGIN_W_NS = f'/{ACCOUNT}{LOGIN}'
FETCH_W_NS = f'/{APIS}{FETCH}'
CATS_W_NS = f'/{API_TYPES}{CATS}'
ADD_WBANK_W_NS = f'/{ADD_API}{ADD_WBANK}'
ADD_FRED_W_NS = f'/{ADD_API}{ADD_FRED}'
WBANK_FORM_W_NS = f'/{ADD_API}{WBANK_FORM}'
FRED_FORM_W_NS = f'/{ADD_API}{FRED_FORM}'

# The following is for our tests... don't put an endpoint
# in here if you don't mean to test it:
VALID_ENDPOINTS = [SIGNUP_W_NS, LOGIN_W_NS, FETCH_W_NS, HELLO,
                   CATS_W_NS, ENDPOINTS]


payment = Namespace(PAYMENT, 'Payments')
api.add_namespace(payment, path='')
api_types = Namespace(API_TYPES, 'API type info')
api.add_namespace(api_types)
account = Namespace(ACCOUNT, 'User Accounts')
api.add_namespace(account)
# dashboard = Namespace('dashboard', 'Dashboards')
# api.add_namespace(dashboard)
add_api = Namespace(ADD_API, 'Adding APIs')
api.add_namespace(add_api)
api_data = Namespace(APIS, 'Getting data from APIs')
api.add_namespace(api_data)


def get_req_headers():
    return dict(request.headers)


@api.route(HELLO)
class Hello(Resource):
    """
    A simple endpoint to ping and see if the server is running.
    """
    def get(self):
        """
        Responds with {"message": "Hello, World!"}
        """
        return {"message": "Hello, World!"}


@api.route(ENDPOINTS)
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


@payment.route(CUSTOMER_PORTAL)
class CustomerPortal(frx.Resource):
    """
    For handling our customer portal.
    """
    @api.expect(customer_portal_fields)
    def post(self):
        """
        Redirects to our payment provider's customer portal page.
        """
        ua.valid_key(get_req_headers())
        return sb.redirect_to_customer_portal(request.json)


@payment.route(CHECKOUT_SESSION)
class CheckoutSession(Resource):
    """
    For creating a Stripe checkout session.
    """
    @api.doc(security=ua.AUTH_KEY)
    @api.expect(checkout_session_fields)
    def post(self):
        ua.valid_key(get_req_headers())
        return sb.redirect_to_pay_prov(request.json)


@api.route(SIGNUP)
@account.route(SIGNUP)
class SignUp(Resource):
    """
    For user signup.
    """
    @api.expect(signup_fields)
    def post(self):
        """
        Create user and return an auth key.
        """
        return ua.signup(request.json)


login_fields = api.model('Login', {
    ua.EMAIL: fields.String,
    ua.PASSWORD: fields.String
})


@api.route(LOGIN)
@account.route(LOGIN)
class Login(Resource):
    """
    For user login.
    """
    @api.expect(login_fields)
    def post(self):
        """
        Login and return an auth key.
        """
        return ua.login(request.json)


@api.route(PW_RESET_TOK)
@account.route(PW_RESET_TOK)
class ReqPwReset(Resource):
    """
    Handles requests for a token to reset a user's password.
    """
    @api.expect(req_pw_reset_fields)
    def post(self):
        """
        Sends password reset link to user.
        """
        return ua.pw_reset_tok(request.json)


@api.route(RESET_PW)
@account.route(RESET_PW)
class ResetPw(Resource):
    """
    Resets a user's password.
    """
    @api.expect(reset_pw_fields)
    def patch(self):
        """
        Sends password reset link to user.
        """
        return ua.reset_pw(request.json)


@api.route(VALID_KEY)
@account.route(VALID_KEY)
class ValidKey(Resource):
    """
    Indicates whether the provided auth key is valid.
    """
    @api.doc(security=ua.AUTH_KEY)
    def get(self):
        """
        If the headers contain a valid key, responds with 200-OK;
        401-unauthorized otherwise.
        """
        return ua.valid_key(get_req_headers())


@api.route(f'/{sfa.SFA_DIR}')
@api.route(f'/{sfa.SFA_DIR}/<path:path>')
class SFAHome(Resource):
    """
    Our class for handling static web pages served from our flaskrestx server.
    """
    def get(self, path=None):
        """
        Return a page from the sfa dashboard.
        """
        if not path:
            return redirect(f'{DASHBOARD}/{wd.DEF_PAGE}')
        return redirect(f'{DASHBOARD}/{path}')


@api.route(f'{DASHBOARD}')
@api.route(f'{DASHBOARD}/<path:path>')
class Dashboard(Resource):
    """
    Our class for handling static web pages served from our flaskrestx server.
    """
    def get(self, path=None):
        """
        Return a page from a dashboard.
        """
        if not path:
            return redirect(f'{DASHBOARD}/{wd.DEF_PAGE}')
        return make_response(
            wd.get_page(
                topdir=PROJ_DIR,
                path=path
            ).read_bytes()
        )


@api.route(CATS)
@api_types.route(CATS)
class Cats(Resource):
    """
    This endpoint lists all API categories.
    """
    def get(self):
        """
        Returns our API categories as a dictionary.
        """
        return cats.fetch_cats_as_dict()


@api_types.route(f'{CATS}/{LIST}')
class Categories(Resource):
    """
    This endpoint lists all API categories.
    """
    def get(self):
        """
        Returns our API categories as a list.
        """
        return {"Categories": cats.fetch_cats()}


@api_types.route(f'{STYPES}/{LIST}')
class STypes(Resource):
    """
    This endpoint lists all valid stypes: these are varieties of date
    series our system can handle.
    """
    def get(self):
        """
        Returns a list of valid stypes.
        """
        return {"STypes": styp.get_valid_stypes()}


@api_types.route(f'{STYPES}/{MAP}')
class STypeMap(Resource):
    """
    This endpoint maps valid stypes to their meaning in English.
    We could add a `lang` param to get other languages.
    """
    def get(self):
        """
        Returns a map of stypes to their meaning.
        """
        return {"SType Map": styp.get_stype_map()}


@api_types.route(f'{DOMAINS}/{LIST}')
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


wbank_dict = {}
for name in wbs.get_flds():
    wbank_dict[name] = fields.String

wbank_fields = api.model('Add World Bank', wbank_dict)


@add_api.route(f'/{CREATE}/WorldBank')
class AddWBankSource(Resource):
    """
    Add WorldBank API.
    """
    @api.response(200, 'Success')
    @api.response(400, 'Validation Error')
    @api.expect(wbank_fields)
    def put(self):
        """
        Add WorldBank API.
        Should be idempotent!
        """
        try:
            wbsrc = wbs.from_dict(request.json)
        except Exception as err:
            raise wz.NotAcceptable(f'Data source initialization error: {err=}')
        ret = wbsrc.to_db()
        if ret == wbs.NO_PERMISSION:
            raise wz.Forbidden("You don't have permission to create APIs.")
        return ret


@add_api.route(f'/{FORMS}/{LIST}')
class ListAPIForms(Resource):
    """
    What APIs can a user add?
    Find out here!
    """
    def get(self):
        return {'Add APIs Menu':
                [{'World Bank': WBANK_FORM_W_NS}, {'FRED': FRED_FORM_W_NS}, ]}


@add_api.route(WBANK_FORM)
class WBankForm(Resource):
    """
    Fetches form for creating WorldBank API.
    """
    def get(self):
        """
        Fetches form for creating WorldBank API.
        """
        return {
            "World Bank data form": wbs.get_form_flds(),
            "Submit": ADD_WBANK_W_NS,
        }


@add_api.route(FRED_FORM)
class FREDForm(Resource):
    """
    Fetches form for creating FRED API.
    """
    def get(self):
        """
        Fetches form for creating FRED API.
        """
        return {
            "FRED data form": frs.get_form_flds(),
            "Submit": ADD_FRED_W_NS,
        }


CAT = 'cat'
SUBSET = 'subset'


@api_data.route('')
class APIs(Resource):
    """
    This endpoint lists all available external APIs.
    If `cat` is filled in get only APIs for that category.
    """
    @api.doc(params={
        CAT: "If not None, get just this category.",
        SUBSET: "If not None, get APIs belonging to just this subset.",
    })
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Not Found')
    def get(self):
        """
        Responds with information on all active APIs.
        """
        args = acmn.get_args(request)
        return apis.fetch_APIs_as_dict(
            cat_code=args.get(CAT),
            subset_nm=args.get(SUBSET)
        )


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
        return {'APIs': apisum.get_summary()}


@api_data.route('/<api_id>')
class APIData(Resource):
    """
    Fetch data from an API with no processing.
    """
    def get(self, api_id):
        """
        Fetches data from api_id with no processing.
        """
        return {"API": dsapi.get_api_data(api_id)}


SEARCH_FOR = 'search_for'


@api_data.route(APISEARCH)
class APISearch(Resource):
    """
    This endpoint searches for an API with a particular string in its name.
    """
    @api.doc(params={
        SEARCH_FOR: "Find APIs with this in their name.",
    })
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Not Found')
    def get(self):
        """
        Responds with all APIs where the name contains the search string.
        """
        args = acmn.get_args(request)
        return apis.search_APIs(args.get(SEARCH_FOR))


@api.route(FETCH)
@api_data.route(FETCH)
class FetchData(Resource):
    """
    Fetch and format the data for one or more API keys.
    """
    @api.doc(params={prms.API_IDS: 'Comma separated list of API IDs',
                     'fmt': '"json", "csv" or "html" (defaults to "json")',
                     'page': 'whether we return full html page or just '
                             'table (applies only where fmt=html)',
                     'spec_file_nm': 'the name of the join spec yaml file',
                     'title': 'The title of the resulting DataSet',
                     'freq': 'The desired result frequency of the result '
                             'dataset.',
                     rh.ORIGIN: 'A date the data should pass through.',
                     rh.SORT: f'The sort order: {ds.ASC} or {ds.DESC}',
                     rh.FILTER: f"Which rows should be filtered, if any. "
                                f"Currently two options are supported: "
                                f"{rh.STRIP_NAN} and {rh.NO_FILTER}."})
    def get(self):
        """
        Fetch and format the data for one or more API keys.
        """
        return rh.handle_fetch_req(request)


@api.route('/<path:path>')
class ClientPage(Resource):
    """
    Returns information to clients about the menu bar.
    """
    def get(self, path=None):
        """
        Returns menu bar options, their descriptions, their links, etc.
        """
        return get_page(path)


@api.errorhandler(ExceptionWithCodeAndMsg)
def _handle_exception_with_code_and_msg(error):
    return {'message': error.message}, int(error.http_code)


if __name__ == "__main__":
    log_info("Warning: you should use api.sh to run the server.")
    app.run(host=LOCAL_HOST, port=DEF_PORT, debug=True)
