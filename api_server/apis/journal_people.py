"""
This is a phony endpoint module that serves as a template
for similar modules we want to create.
"""
# Real imports!
from http import HTTPStatus

from flask import request

from flask_restx import fields, Namespace, Resource

import werkzeug.exceptions as wz

from api_server.consts import (
    CODE,
    DELETE,
    EDIT,
    FIELDS,
    FORM,
    MAP,
    MESSAGE,
    PASS_PHRASE,
    RETRIEVE,
)

# import common.api_common as acmn

# import security.sec_manager as sm

# Fake imports! You have to fill these in with your actual
# fields / form / query modules.
# But they ought to work as is!
import journal.people.fields as tflds
import journal.people.form as tform
import journal.people.query as tqry

PEOPLE = 'People'

api = Namespace(PEOPLE, 'A template for how to set up a basic namespace.')
parser = api.parser()

PEOPLE_FIELDS = 'People fields'


@api.route(f'/{FIELDS}')
class PeopleFields(Resource):
    """
    Get the People fields.
    """
    def get(self):
        """
        Get the People fields.
        """
        return {PEOPLE_FIELDS: tflds.get_flds()}


PEOPLE_FORM = 'People query form'


@api.route(f'/{FORM}')
class PeopleForm(Resource):
    """
    Get the form for querying the People data.
    """
    def get(self):
        """
        Get the form for querying the People data.
        """
        return {PEOPLE_FORM: tform.get_form()}


PEOPLES = 'Peoples'


@api.route(f'/{MAP}')
class PeopleMap(Resource):
    """
    This endpoint serves People data as a dict.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Data not found')
    @api.doc(params=tform.get_form_descr())
    def get(self):
        """
        Returns People data.
        Right now the possible parameter is ignored.
        """
        templs = tqry.fetch_dict()
        return {PEOPLES: templs}


DEL_PEOPLE_FLDS = api.model('DeletePeopleEntry', {
    PASS_PHRASE: fields.String,
})


@api.route(f'/{DELETE}/<code>')
@api.expect(parser)
class PeopleDelete(Resource):
    """
    Deletes an existing entry in the template
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Entry not found')
    @api.response(HTTPStatus.NOT_ACCEPTABLE, 'Not acceptable')
    @api.expect(DEL_PEOPLE_FLDS)
    def delete(self, code):
        jdata = request.json
        pass_phrase = jdata.pop(PASS_PHRASE, None)
        # auth_key = acmn.get_auth_key_from_request(request)
        # if not sm.is_valid_auth_key(sm.PEOPLE, sm.DELETE, auth_key):
        if False:
            raise wz.Forbidden('Invalid auth-key.')
        try:
            tqry.delete(code, pass_phrase)
            return {MESSAGE: 'People entry deleted!'}
        except ValueError:
            raise wz.NotFound(f'Term not found: {code}')


@api.route(f'/{RETRIEVE}/<code>')
class PeopleRetrieve(Resource):
    """
    Get a single template entry.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Data not found')
    def get(self, code):
        entry = tqry.fetch_by_key(code)
        if entry:
            return entry
        else:
            raise wz.NotFound(f'No template entry with {code=}')


EDIT_PEOPLE_FLDS = api.model('EditPeopleEntry', {
    CODE: fields.String,
})


@api.route(f'/{EDIT}/<code>')
@api.expect(parser)
class PeopleEdit(Resource):
    """
    Edit a single template entry.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Entry not found')
    @api.response(HTTPStatus.NOT_ACCEPTABLE, 'Not acceptable')
    @api.expect(EDIT_PEOPLE_FLDS)
    def put(self, code):
        jdata = request.json
        pass_phrase = jdata.pop(PASS_PHRASE, None)
        print(f'{pass_phrase=}')
        # auth_key = acmn.get_auth_key_from_request(request)
        # if not sm.is_valid_auth_key(sm.PEOPLE, sm.UPDATE, auth_key):
        if False:
            # Put the line two above back if you need security.
            raise wz.Forbidden('Invalid auth-key.')
        try:
            if not tqry.update(code, jdata, pass_phrase):
                raise wz.NotFound(f'{code=} not found for updating')
        except ValueError as e:
            raise wz.NotAcceptable(f'Error updating code: {e}')
        return {MESSAGE: 'People entry updated.'}
