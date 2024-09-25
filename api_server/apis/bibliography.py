"""
Bibliography endpoints.
"""
from http import HTTPStatus

from flask import request

from flask_restx import fields, Namespace, Resource

import werkzeug.exceptions as wz

import backendcore.api.common as acmn
from backendcore.common.constants import AUTH
from backendcore.security.constants import NOT_PERMITTED
import backendcore.security.sec_manager2 as sm2

from api_server.consts import (
    BIBLIO,
    CREATE,
    DELETE,
    EDIT,
    FORM,
    FIELDS,
    MESSAGE,
    MAP,
)

import bibliography.fields as flds
from bibliography.fields import (
    AUTHORS,
    KEYWORDS,
    TITLE,
    SEC_TYPE,
)
import bibliography.form as form
import bibliography.query as qry

api = Namespace(BIBLIO, 'Bibliography.')
parser = api.parser()
parser.add_argument(AUTH, location='headers')


BIBLIO_FORM = 'Bibliography Form'


@api.route(f'/{FORM}')
class BibliographyForm(Resource):
    """
    Returns the bibliography form.
    """
    def get(self):
        """
        Returns the bibliography form.
        """
        return {BIBLIO_FORM: form.get_form()}


BIBLIO_FIELDS = 'Bibliography Fields'


@api.route(f'/{FIELDS}')
class BibliographyFields(Resource):
    """
    Returns the bibliography fields.
    """
    def get(self):
        """
        Returns the bibliography fields.
        """
        return {BIBLIO_FIELDS: flds.get_flds()}


BIBLIO_MAP = 'Bibliography Map'


@api.route(f'/{MAP}')
class BibliographyMap(Resource):
    """
    Returns all bibliography entries in a dictionary
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Not Found')
    @api.doc(params=form.get_form_descr())
    def get(self):
        args = acmn.get_args_from_req(request)
        authors = args.get(AUTHORS)
        keywords = args.get(KEYWORDS)
        title = args.get(TITLE)
        sec_type = args.get(SEC_TYPE)
        if sec_type:
            sec_type = sec_type.split(',')
        data = {}
        if authors or keywords or title or sec_type:
            data = qry.search_by_authors_keywords_title(authors,
                                                        keywords,
                                                        title,
                                                        sec_type)
        else:
            data = qry.fetch_dict()
        return {BIBLIO_MAP: qry.format_for_disp(data)}


NEW_BIBLIO_FLDS = api.model('AddBiblioEntry', {
    TITLE: fields.String,
    flds.PUB_TYPE: fields.String,
    flds.PUBLISHER: fields.String,
    flds.JOURNAL: fields.String,
    flds.PUB_DATE: fields.String,
    flds.VOLUME: fields.String,
    flds.ISSUE: fields.String,
    flds.EDITION: fields.String,
    flds.MEDIUM: fields.String,
    AUTHORS: fields.String,
    flds.EDITORS: fields.String,
    flds.TRANSLATORS: fields.String,
    flds.REVIEWEES: fields.String,
    KEYWORDS: fields.String,
    flds.CITY: fields.String,
    flds.ISBN: fields.String,
    flds.LANGUAGE: fields.String,
    flds.ABSTRACT: fields.String,
    flds.DOI: fields.String,
    flds.URL: fields.String,
    SEC_TYPE: fields.String,
})


BIBLIO_ADD_FORM = 'Bibliography Add Form'


@api.route(f'/{CREATE}/{FORM}')
class AddNewBibliographyForm(Resource):
    """
    Form to add a new entry to the Bibliography.
    """
    def get(self):
        return {BIBLIO_ADD_FORM: form.get_create_form()}


@api.route(f'/{CREATE}')
@api.expect(parser)
class CreateNewBibliographyEntry(Resource):
    """
    Add a new entry to the bibliography.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_ACCEPTABLE, 'Not acceptable')
    @api.expect(NEW_BIBLIO_FLDS)
    def put(self):
        """
        Add a new biblio entry.
        Should be idempotent!
        """
        jdata = request.json
        (auth_key, user_id) = acmn.get_auth_key_and_user(request)
        if not sm2.is_permitted(sm2.BIBLIO, sm2.CREATE,
                                user_id=user_id, auth_key=auth_key):
            raise wz.Forbidden(NOT_PERMITTED)
        try:
            qry.add(jdata)
        except Exception as err:
            raise wz.NotAcceptable(f'Bibliography entry initialization error: '
                                   f'{err=}')
        return {MESSAGE: 'Bibliography entry added!'}


@api.route(f'/{DELETE}/<entry_id>')
@api.expect(parser)
class DeleteBibliographyEntry(Resource):
    """
    Deletes an existing entry in the bibliography.
    Requires an exact mongo id match.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Entry not found')
    @api.response(HTTPStatus.NOT_ACCEPTABLE, 'Not acceptable')
    def delete(self, entry_id):
        (auth_key, user_id) = acmn.get_auth_key_and_user(request)
        try:
            if not sm2.is_permitted(sm2.BIBLIO, sm2.DELETE,
                                    user_id=user_id, auth_key=auth_key):
                raise wz.Forbidden(NOT_PERMITTED)
            if not qry.delete(entry_id):
                raise wz.NotFound(f'Entry with id {entry_id=} not found')
        except ValueError as e:
            raise wz.NotAcceptable(f'Error deleting entry: {e}')
        return {MESSAGE: 'Bibliography entry deleted!'}


UPDATE_BIBLIO_FLDS = api.model('UpdateBiblioEntry', {
    TITLE: fields.String,
    flds.PUB_TYPE: fields.String,
    flds.PUBLISHER: fields.String,
    flds.JOURNAL: fields.String,
    flds.PUB_DATE: fields.String,
    flds.VOLUME: fields.String,
    flds.ISSUE: fields.String,
    flds.EDITION: fields.String,
    flds.MEDIUM: fields.String,
    AUTHORS: fields.String,
    flds.EDITORS: fields.String,
    flds.TRANSLATORS: fields.String,
    flds.REVIEWEES: fields.String,
    KEYWORDS: fields.String,
    flds.CITY: fields.String,
    flds.ISBN: fields.String,
    flds.LANGUAGE: fields.String,
    flds.ABSTRACT: fields.String,
    flds.DOI: fields.String,
    flds.URL: fields.String,
    SEC_TYPE: fields.String,
})


@api.route(f'/{EDIT}/<entry_id>')
@api.expect(parser)
class UpdateBibliographyEntry(Resource):
    """
    Update a single bibliography entry.
    Requires an exact id match.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Entry not found')
    @api.response(HTTPStatus.NOT_ACCEPTABLE, 'Not acceptable')
    @api.expect(UPDATE_BIBLIO_FLDS)
    def put(self, entry_id):
        jdata = request.json
        (auth_key, user_id) = acmn.get_auth_key_and_user(request)
        if not sm2.is_permitted(sm2.BIBLIO, sm2.UPDATE,
                                user_id=user_id, auth_key=auth_key):
            raise wz.Forbidden('Invalid auth-key.')
        try:
            if not qry.update(entry_id, jdata):
                raise wz.NotFound(f'Entry with id {entry_id=} not found')
        except ValueError as e:
            raise wz.NotAcceptable(f'Error updating entry: {e}')
        return {MESSAGE: 'Bibliography entry updated!'}
