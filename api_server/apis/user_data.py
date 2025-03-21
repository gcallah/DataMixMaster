
"""
User data endpoints.
"""
from http import HTTPStatus

from flask import request
from flask_restx import fields, Resource
import werkzeug.exceptions as wz

from backendcore.api.user_data import (
    api,
    parser,
)
from backendcore.emailer.user_email import normalize_email
import backendcore.security.auth_key as ak
import backendcore.users.edit_groups as egrp
import backendcore.users.query as uqry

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
    LIST,
    REPLACE,
    USER_ID,
)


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
