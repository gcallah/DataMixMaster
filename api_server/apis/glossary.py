"""
Glossary endpoints.
"""
from http import HTTPStatus

from flask import request

from flask_restx import fields, Namespace, Resource

import werkzeug.exceptions as wz

from backendcore.common.constants import AUTH
from backendcore.security.constants import NOT_PERMITTED
import backendcore.security.sec_manager2 as sm2
from backendcore.users.query import fetch_id_by_auth_key

from api_server.consts import (
    CREATE,
    DELETE,
    EDIT,
    EMAIL,
    FIELDS,
    FORM,
    GLOSSARY,
    MAP,
    MESSAGE,
    PASS_PHRASE,
    RETRIEVE,
    USER_ID,
)

import backendcore.api.common as acmn

import glossary.fields as gflds
from glossary.fields import (
    ACRONYM,
    DEFINITION,
    MORE_INFO,
    SEC_TYPE,
    TERM,
)
import glossary.form as gform
import glossary.query as gqry

api = Namespace(GLOSSARY, 'Definitions for terms, abbreviations and acronyms.')
parser = api.parser()
parser.add_argument(AUTH, location='headers')

GLOSSARY_FIELDS = 'Glossary Fields'
GLOSSARY_FORM = 'Glossary Form'
GLOSSARY_MAP = 'Glossary Map'

ACTION_NOT_PERM = 'Action not permitted.'


def get_auth_key_and_user(jdata, request):
    auth_key = acmn.get_auth_key_from_request(request)
    user_id = jdata.get(USER_ID, None)
    if not user_id:
        user_id = jdata.get(EMAIL, None)
    if not user_id:
        user_id = fetch_id_by_auth_key(auth_key)
    return (auth_key, user_id)


@api.route(f'/{FIELDS}')
class GlossaryFields(Resource):
    """
    Returns all glossary entries in a list
    """
    def get(self):
        return {GLOSSARY_FIELDS: gflds.get_flds()}


@api.route(f'/{FORM}')
class GlossaryForm(Resource):
    """
    Returns all glossary entries in a list
    """
    def get(self):
        return {GLOSSARY_FORM: gform.get_form()}


@api.route(f'/{MAP}')
class GlossaryMap(Resource):
    """
    Returns all glossary entries in a dict.
    Search by term takes precedence.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Not Found')
    @api.doc(params=gform.get_form_descr())
    def get(self):
        args = acmn.get_args_from_req(request)
        term = args.get(TERM)
        acro = args.get(ACRONYM)
        sec_type = args.get(SEC_TYPE)
        data = {}
        if term:
            data = gqry.search_by_term(term)
        elif acro:
            data = gqry.search_by_acronym(acro)
        elif sec_type:
            data = gqry.search_by_sec_type(sec_type)
        else:
            data = gqry.fetch_dict()
        for entry in data.values():
            more = entry.get(MORE_INFO, None)
            if more:
                entry[MORE_INFO] = acmn.make_md_link(gflds.MORE_INFO_DISP_NM,
                                                     entry[MORE_INFO])
        return {GLOSSARY_MAP: data}


NEW_GLSRY_FLDS = api.model('AddNewGlossaryEntry', {
    TERM: fields.String,
    ACRONYM: fields.String,
    DEFINITION: fields.String,
    SEC_TYPE: fields.String,
    gflds.SOURCE: fields.String,
    MORE_INFO: fields.String,
    PASS_PHRASE: fields.String,
})


GLOSSARY_ADD_FORM = 'Glossary Add Form'


@api.route(f'/{CREATE}/{FORM}')
class GlossaryAddForm(Resource):
    """
    Form to add a new entry to the glossary.
    """
    def get(self):
        return {GLOSSARY_ADD_FORM: gform.get_create_form()}


@api.route(f'/{CREATE}')
@api.expect(parser)
class GlossaryAdd(Resource):
    """
    Add a new entry to the glossary.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_ACCEPTABLE, 'Not acceptable')
    @api.expect(NEW_GLSRY_FLDS)
    def put(self):
        """
        Add a new glossary entry.
        Should be idempotent!
        """
        jdata = request.json
        (auth_key, user_id) = get_auth_key_and_user(jdata, request)
        if not sm2.is_permitted(sm2.GLOSSARY, sm2.CREATE,
                                user_id=user_id, auth_key=auth_key):
            raise wz.Forbidden(ACTION_NOT_PERM)
        try:
            gqry.add(jdata)
        except Exception as err:
            raise wz.NotAcceptable(f'Glossary entry initialization error: '
                                   f'{err=}')
        return {MESSAGE: 'Glossary entry added!'}


@api.route(f'/{DELETE}/<term>')
@api.expect(parser)
class GlossaryDelete(Resource):
    """
    Deletes an existing entry in the glossary
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Entry not found')
    @api.response(HTTPStatus.NOT_ACCEPTABLE, 'Not acceptable')
    def delete(self, term):
        (auth_key, user_id) = get_auth_key_and_user(request.json,
                                                    request)
        if not sm2.is_permitted(sm2.GLOSSARY, sm2.DELETE,
                                user_id=user_id, auth_key=auth_key):
            raise wz.Forbidden(NOT_PERMITTED)
        try:
            gqry.delete(term)
            return {MESSAGE: 'Glossary entry deleted!'}
        except ValueError:
            raise wz.NotFound(f'Term not found: {term}')


@api.route(f'/{RETRIEVE}/<term>')
class GlossaryRetrieve(Resource):
    """
    Get a single glossary entry.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Data not found')
    def get(self, term):
        entry = gqry.fetch_by_key(term)
        if entry:
            return entry
        else:
            raise wz.NotFound(f'No glossary entry with {term=}')


EDIT_GLSRY_FLDS = api.model('UpdateGlossaryEntry', {
    TERM: fields.String,
    ACRONYM: fields.String,
    DEFINITION: fields.String,
    gflds.SOURCE: fields.String,
    gflds.MORE_INFO: fields.String,
    PASS_PHRASE: fields.String,
})


@api.route(f'/{EDIT}/<term>')
@api.expect(parser)
class GlossaryUpdate(Resource):
    """
    Update a single glossary entry.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Entry not found')
    @api.response(HTTPStatus.NOT_ACCEPTABLE, 'Not acceptable')
    @api.expect(EDIT_GLSRY_FLDS)
    def put(self, term):
        jdata = request.json
        (auth_key, user_id) = get_auth_key_and_user(jdata, request)
        if not sm2.is_permitted(sm2.GLOSSARY, sm2.UPDATE,
                                user_id=user_id, auth_key=auth_key):
            raise wz.Forbidden(ACTION_NOT_PERM)
        try:
            if not gqry.update(term, jdata):
                raise wz.NotFound(f'{term=} not found for updating')
        except ValueError as e:
            raise wz.NotAcceptable(f'Error updating term: {e}')
        return {MESSAGE: 'Glossary entry updated.'}
