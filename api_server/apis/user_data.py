
"""
User data endpoints.
"""
from http import HTTPStatus

from flask import request
from flask_restx import fields, Namespace, Resource
import werkzeug.exceptions as wz

from backendcore.api.constants import MESSAGE
from backendcore.emailer.user_email import normalize_email
import backendcore.emailer.pw_reset as pwr
import backendcore.security.auth_key as ak
import backendcore.security.settings as secset
import backendcore.security.password as pw
import backendcore.users.edit_groups as egrp
import backendcore.users.query as uqry
import backendcore.users.login as lgn
import backendcore.users.signup as su

from backendcore.users.query import (
    FIRST_NAME,
    LAST_NAME,
    PASSWORD,
    ORG,
    RPT_RECIPS,
)

import backendcore.api.common as acmn
from backendcore.api.common import get_auth_key_from_request
from common.constants import EMAIL


from api_server.consts import (
    ADD,
    AUTH_KEY,
    LIST,
    LOGIN,
    REPLACE,
    SIGNUP,
    USER_DATA,
    USER_ID,
)

from api_server.utils import get_req_headers

api = Namespace(USER_DATA, 'Data about our users.')
parser = api.parser()
parser.add_argument(ak.AUTH, location='headers')

FIRST_TEMP = 'first_id'
LAST_TEMP = 'last_id'
NEW_RECIPS_KEY = 'New recipients'
PW_RESET_TOK = 'pw_reset_token'
RECIP_EMAIL = 'recip_email'
RESET_PW = 'reset_pw'
VALID_KEY = 'valid_key'
EDIT_GRP_USERS = 'edit_grp_users'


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


EDIT_GRP = 'Edit group'


@api.route(f'/{EDIT_GRP_USERS}/<grp>')
class EditGroups(Resource):
    def get(self, grp):
        grp = egrp.fetch_edit_group_users(grp)
        return {EDIT_GRP: grp}


def signup(email, passwd, fname, lname, org=None):
    """
    Little func to share with tests.
    """
    return su.signup(email, passwd, fname, lname, org=org)


@api.route(f'/{SIGNUP}')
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
            if (FIRST_NAME in args):
                first = args[FIRST_NAME]
            elif (FIRST_TEMP in args):
                first = args[FIRST_TEMP]
            if (LAST_NAME in args):
                last = args[LAST_NAME]
            elif (LAST_TEMP in args):
                last = args[LAST_TEMP]
            auth_key = signup(normalize_email(args[EMAIL]), args[PASSWORD],
                              first, last, args.get(ORG))
            return {AUTH_KEY: auth_key}
        except ValueError as e:
            raise wz.Conflict(f'Could not sign up user: {str(e)}')


login_fields = api.model('Login', {
    EMAIL: fields.String,
    PASSWORD: fields.String
})


@api.route(f'/{LOGIN}')
class Login(Resource):
    """
    For user login.
    """
    @api.expect(login_fields)
    def post(self):
        """
        Login and return an auth key.
        """
        if auth_key := lgn.login(normalize_email(request.json[EMAIL]),
                                 request.json[PASSWORD]):
            return {AUTH_KEY: auth_key}
        else:
            raise wz.Unauthorized("Your email or password is invalid.")


SERVER = 'server'


@api.route(f'/{PW_RESET_TOK}/<email>')
class ReqPwReset(Resource):
    """
    Handles requests for a token to reset a user's password.
    """
    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.NOT_ACCEPTABLE.value, 'Not acceptable')
    @api.doc(params={SERVER: 'Optional server to use in reset link.'})
    def get(self, email):
        """
        Sends password reset link to user.
        """
        email = normalize_email(email)
        tok = pw.create_pw_reset_token(email)
        if not tok:
            raise wz.NotAcceptable(f"Can't create password reset: {email=}")
        seconds = secset.get_pw_reset_ttl_seconds()
        try:
            pwr.send_pw_reset(tok, email, seconds)
        except ValueError as e:
            raise wz.NotAcceptable('Perhaps you forgot to set base url env '
                                   + f'var? {e}')
        return {MESSAGE: 'Password reset token sent.'}


NEW_PW = 'new_password'


reset_pw_fields = api.model('ResetPassword', {
    USER_ID: fields.String,
    PW_RESET_TOK: fields.String,
    NEW_PW: fields.String,
})


@api.route(f'/{RESET_PW}')
class ResetPassword(Resource):
    """
    Resets a user's password.
    """
    @api.expect(reset_pw_fields)
    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.NOT_ACCEPTABLE.value, 'Not acceptable')
    def patch(self):
        """
        Resets the user's password if they have a valid token.
        """
        try:
            args = request.json
            return pw.reset_pw(args[USER_ID], args[PW_RESET_TOK],
                               args[NEW_PW])
        except Exception as err:
            raise wz.NotAcceptable(f'Password reset error: {str(err)}')


is_valid_key_fields = api.model('ResetPassword', {
    USER_ID: fields.String,
})


@api.route(f'/{VALID_KEY}')
class IsValidKey(Resource):
    """
    Indicates whether the provided auth key is valid.
    """
    @api.doc(security=AUTH_KEY)
    @api.expect(is_valid_key_fields)
    def get(self):
        """
        If the headers contain a valid key, responds with 200-OK;
        401-unauthorized otherwise.
        """
        hdrs = get_req_headers(request)
        if AUTH_KEY not in hdrs:
            raise wz.Unauthorized('Login key missing from headers.')
        else:
            auth_key = hdrs[AUTH_KEY]
        """
        Temporarily commented out until the issue w/ frontend login is resolved
        args = request.json
        if args is None or USER_ID not in args:
            raise wz.Unauthorized('User_id missing from headers.')
        valid = ak.is_valid_key(args[USER_ID], hdrs[AUTH_KEY])
        """
        valid = ak.is_valid_key_only(auth_key)
        if not valid:
            raise wz.Unauthorized(f'Invalid login key: {auth_key=}')
        else:
            return {AUTH_KEY: 'valid'}


add_recip_fields = api.model('AddRecip', {
    USER_ID: fields.String,
    RECIP_EMAIL: fields.String,
})


@api.route(f'/{RPT_RECIPS}/{ADD}')
@api.expect(parser)
class AddRecip(Resource):
    """
    Add a report recipient to a user's account.
    """
    @api.expect(add_recip_fields)
    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.NOT_ACCEPTABLE.value, 'Not acceptable')
    def post(self):
        user_id = request.json[USER_ID]
        new_recip = normalize_email(request.json[RECIP_EMAIL])
        auth_key = get_auth_key_from_request(request)
        if not ak.is_valid_key(user_id, auth_key):
            raise wz.Unauthorized(f'Invalid login key: {auth_key=}')
        try:
            if not uqry.add_rpt_recip(user_id, new_recip):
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


@api.route(f'/{RPT_RECIPS}/{REPLACE}')
@api.expect(parser)
class ReplaceRecips(Resource):
    """
    Replace report recipients for a user's account.
    """
    @api.expect(replace_recips_fields)
    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.NOT_ACCEPTABLE.value, 'Not acceptable')
    def post(self):
        user_id = request.json[USER_ID]
        new_recips = request.json.get(NEW_RECIPS, [])
        auth_key = get_auth_key_from_request(request)
        if not ak.is_valid_key(user_id, auth_key):
            raise wz.Unauthorized(f'Invalid login key: {auth_key=}')
        if new_recips:
            new_recips = acmn.list_from_sep_args(new_recips)
        if not uqry.replace_rpt_recips(user_id, new_recips):
            raise wz.NotAcceptable(f'No such user: {user_id=}')
        else:
            return {NEW_RECIPS_KEY: new_recips}


@api.route(f'/{RPT_RECIPS}/{LIST}/<user_id>')
@api.expect(parser)
class ListRecips(Resource):
    """
    List recipients associated to a user's account.
    Note: Email normalization is used because user_id is email currently
    """
    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.NOT_FOUND.value, 'Not found')
    def get(self, user_id):
        recips = uqry.get_rpt_recips(normalize_email(user_id))
        auth_key = get_auth_key_from_request(request)
        if not ak.is_valid_key(user_id, auth_key):
            raise wz.Unauthorized(f'Invalid login key: {auth_key=}')
        if recips is None:
            raise wz.NotFound(f'{user_id=} not found')
        else:
            return recips
